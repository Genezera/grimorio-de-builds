# Build Grimoire API

*[Português](README.pt-BR.md)*

A read-only JSON API over the data of the Build Grimoire: 17 builds, about 2,300 items and the 5,000 nodes of the Path of Exile 2 passive tree. PHP 8.4, Laminas MVC, Doctrine ORM, MySQL, Redis and Nginx.

> This product isn't affiliated with or endorsed by Grinding Gear Games in any way.

## Start it

You only need Docker.

```bash
cd api
docker compose up
```

The first start builds the image, creates the tables and imports the data. When it is ready, open <http://localhost:8080/api>. If port 8080 is taken, write `PORT=8090` in a file named `api/.env` and start again. After changing code or data, or after a `git pull`, use `docker compose up --build`.

## Endpoints

| Address | Filters | Sort |
|---|---|---|
| `/api` | | |
| `/api/builds`, `/api/builds/{slug}` | `q` `class` `ascendancy` `tag` `outdated` `item` `passive` | `title` `ease` `clear` `boss` |
| `/api/items`, `/api/items/{slug}` | `q` `kind` `class` `min_level` `max_level` `build` | `name` `level` `price` |
| `/api/passives`, `/api/passives/{id}` | `q` `type` `ascendancy` `build` | `name` `id` |

Lists also take `order` (`asc`, `desc`), `page` and `per_page` (up to 100). `sort=price` lists only the items that have a price. Full description: [docs/openapi.json](docs/openapi.json).

```bash
curl "http://localhost:8080/api/builds?tag=crit&sort=ease&order=desc"
curl "http://localhost:8080/api/items?kind=unique&class=Helmet&max_level=20"
curl "http://localhost:8080/api/passives?type=keystone&q=mana"
curl "http://localhost:8080/api/items/unique-headhunter"      # also says which builds use it
```

A wrong filter is an error with an explanation, never silently ignored:

```json
{"error":{"status":400,"message":"\"per_page\" must be a whole number from 1 to 100."}}
```

## How it works

```
request → Nginx → public/index.php → route → controller → cache (Redis)
                                                 └ miss → repository (Doctrine) → MySQL
                                                              └ entity → toSummary()/toArray() → JSON
```

| Part | Where | What it does |
|---|---|---|
| Routes and services | `module/Grimoire/config/module.config.php` | Which address goes to which controller |
| Controllers | `src/Controller` | `ApiController` holds what they share: read-only check, cache, paging. Each one only names its entity |
| Entities | `src/Entity` | `Build`, `Item`, `Passive`, `Dataset` and their relations |
| Repositories | `src/Repository` | One `search()` per entity: each filter adds one condition to the query |
| Filter checks | `src/Http/Query.php` | Refuses unknown names, wrong types and values out of range |
| Errors | `src/Module.php` | Turns every error into JSON. Internal details go to the log, not to the visitor |
| Import | `src/Import/Importer.php` | Replaces the data in one transaction |

```
build ──< build_item >── item
  └────< build_passive >── passive ──< passive_connection >── passive
```

## Why it is built this way

- **The data comes from files, not from the game.** `tools/export_api.py` writes `api/data/*.json` from what the site already collects. The API knows nothing about the scrapers, and the files are the contract between the two.
- **The import replaces everything in one transaction.** The data changes about once a week, so finding differences would add code for no gain. If a file is broken, the previous data stays.
- **The cache is cleared by the import.** Between two imports the answers cannot change, so they are kept for an hour, or until the next import. If Redis stops, requests go straight to MySQL.
- **Doctrine is connected by one small factory** instead of an extra module: less to learn, and it allows the current major version of the ORM.
- **Passives keep the game's own id.** It is stable, and the site uses the same number.
- **Search uses `LIKE '%text%'`**, which reads the whole table. With 5,000 rows that is fast enough; with far more data it should become a full-text index.

## Tests

```bash
docker compose run --rm --build test
```

It runs PHPUnit on a separate MySQL database and PHPStan. With PHP 8.4 and Composer installed, `composer install && composer test` runs the same tests on SQLite in memory, without Docker; only the migration test is skipped.

[`.github/workflows/api.yml`](../.github/workflows/api.yml) starts the whole stack whenever someone changes the API, calls the endpoints, checks that the second answer comes from Redis and that the API survives without it.

## Everyday tasks

```bash
# after api/data or the code changed (the import runs on every start)
docker compose up --build

# new migration after changing an entity; the file appears in api/migrations
docker compose run --rm --build -v ./migrations:/app/migrations php php bin/console migrations:diff

# stop; add -v to erase the database
docker compose down
```

## Limits

- Items and passives belong to the current patch. A guide written for an older patch lists what no longer exists in `removed_items` and `removed_passives`.
- Prices are the ones poe.ninja gave on the day shown in `meta.prices_on`, not live.
- For uniques with random or variant mods, `mods` holds every possible one. For the few uniques the sources do not describe, it is empty.
