# API do Build Grimoire

*[English](README.md)*

API JSON, só de leitura, com os dados do Build Grimoire: 17 builds, cerca de 2.300 itens e os 5.000 nós da árvore passiva de Path of Exile 2. PHP 8.4, Laminas MVC, Doctrine ORM, MySQL, Redis e Nginx.

> This product isn't affiliated with or endorsed by Grinding Gear Games in any way.

## Como iniciar

Você só precisa do Docker.

```bash
cd api
docker compose up
```

Na primeira vez ele monta a imagem, cria as tabelas e importa os dados. Quando terminar, abra <http://localhost:8080/api>. Se a porta 8080 estiver ocupada, escreva `PORT=8090` num arquivo chamado `api/.env` e inicie de novo. Depois de mudar código ou dados, ou de um `git pull`, use `docker compose up --build`.

## Endpoints

| Endereço | Filtros | Ordenação |
|---|---|---|
| `/api` | | |
| `/api/builds`, `/api/builds/{slug}` | `q` `class` `ascendancy` `tag` `outdated` `item` `passive` | `title` `ease` `clear` `boss` |
| `/api/items`, `/api/items/{slug}` | `q` `kind` `class` `min_level` `max_level` `build` | `name` `level` `price` |
| `/api/passives`, `/api/passives/{id}` | `q` `type` `ascendancy` `build` | `name` `id` |

As listas também aceitam `order` (`asc`, `desc`), `page` e `per_page` (até 100). `sort=price` lista só os itens que têm preço. Descrição completa: [docs/openapi.json](docs/openapi.json).

## Como funciona

1. O Nginx manda todo endereço para `public/index.php`.
2. O Laminas escolhe o controller pela rota (`module/Grimoire/config/module.config.php`).
3. O controller procura a resposta pronta no Redis.
4. Se não houver, o repositório monta a consulta com o Doctrine, um filtro por condição, e o MySQL responde.
5. A entidade vira array (`toSummary()` na lista, `toArray()` no detalhe) e sai como JSON.

## Por que fiz assim

- **Os dados vêm de arquivos, não do jogo.** `tools/export_api.py` gera `api/data/*.json` com o que o site já coleta. A API não conhece os coletores; os arquivos são o contrato entre os dois lados.
- **A importação troca tudo numa transação.** Os dados mudam cerca de uma vez por semana, então calcular diferenças seria código a mais sem ganho. Se um arquivo vier quebrado, os dados anteriores ficam.
- **A importação limpa o cache.** Entre duas importações as respostas não mudam, então ficam guardadas por uma hora ou até a próxima importação. Se o Redis parar, as consultas vão direto ao MySQL.
- **O Doctrine é ligado por uma factory pequena**, sem módulo extra: menos coisa para aprender, e permite usar a versão atual do ORM.
- **As passivas usam o id do próprio jogo**, que é o mesmo número usado no site.
- **A busca usa `LIKE '%texto%'`**, que lê a tabela inteira. Com 5.000 linhas é rápido; com muito mais dados, viraria um índice de texto.

## Testes

```bash
docker compose run --rm --build test
```

Roda o PHPUnit num banco MySQL separado e o PHPStan. Com PHP 8.4 e Composer instalados, `composer install && composer test` roda os mesmos testes em SQLite, sem Docker; só o teste das migrations é pulado.

## Limites

- Itens e passivas são do patch atual. Um guia feito para um patch antigo mostra o que não existe mais em `removed_items` e `removed_passives`.
- Os preços são os que o poe.ninja informou no dia indicado em `meta.prices_on`, não ao vivo.
- Em uniques com mods aleatórios ou variantes, `mods` traz todos os possíveis. Nos poucos que as fontes não descrevem, vem vazio.
