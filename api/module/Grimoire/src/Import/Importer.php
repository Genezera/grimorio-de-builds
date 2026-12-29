<?php

declare(strict_types=1);

namespace Grimoire\Import;

use DateTimeImmutable;
use Doctrine\ORM\EntityManager;
use Grimoire\Controller\ApiController;
use Grimoire\Entity\Build;
use Grimoire\Entity\Dataset;
use Grimoire\Entity\Item;
use Grimoire\Entity\Passive;
use RuntimeException;
use Symfony\Contracts\Cache\TagAwareCacheInterface;

/**
 * Replaces the whole database content with the files made by tools/export_api.py.
 *
 * Everything happens in one transaction: if a file is wrong, the previous data stays and the API keeps answering.
 */
final class Importer
{
    public function __construct(private readonly EntityManager $entities, private readonly TagAwareCacheInterface $cache)
    {
    }

    /** @return array{builds: int, items: int, passives: int} */
    public function import(string $directory): array
    {
        $dataset  = $this->read($directory, 'dataset');
        $items    = $this->read($directory, 'items');
        $passives = $this->read($directory, 'passives');
        $builds   = $this->read($directory, 'builds');

        $this->entities->wrapInTransaction(function () use ($dataset, $items, $passives, $builds): void {
            // The join tables empty themselves: their foreign keys use ON DELETE CASCADE.
            foreach ([Build::class, Item::class, Passive::class, Dataset::class] as $entity) {
                $this->entities->createQuery("DELETE FROM $entity e")->execute();
            }
            $this->entities->clear();

            $this->entities->persist(new Dataset($dataset['league'], $dataset['patch'], new DateTimeImmutable($dataset['gameDataOn']), new DateTimeImmutable($dataset['pricesOn'])));
            $itemBySlug  = $this->items($items);
            $passiveById = $this->passives($passives);
            foreach ($builds as $row) {
                $this->build($row, $itemBySlug, $passiveById);
            }
        });

        $this->entities->clear();
        $this->cache->invalidateTags([ApiController::CACHE_TAG]);

        return ['builds' => count($builds), 'items' => count($items), 'passives' => count($passives)];
    }

    /**
     * @param array<array-key, mixed> $rows
     * @return array<string, Item>
     */
    private function items(array $rows): array
    {
        $bySlug = [];
        foreach ($rows as $row) {
            $price = $row['price'] ?? [];
            $item  = new Item(
                $row['slug'],
                $row['name'],
                $row['kind'],
                $row['itemClass'],
                $row['base'],
                $row['level'],
                $row['mods'],
                isset($price['amount']) ? (float) $price['amount'] : null,
                $price['currency'] ?? null,
                $price['listings'] ?? null,
            );
            $this->entities->persist($item);
            $bySlug[$row['slug']] = $item;
        }

        return $bySlug;
    }

    /**
     * @param array<array-key, mixed> $rows
     * @return array<int, Passive>
     */
    private function passives(array $rows): array
    {
        $byId = [];
        foreach ($rows as $row) {
            $byId[$row['id']] = new Passive($row['id'], $row['name'], $row['type'], $row['ascendancy'], $row['stats']);
            $this->entities->persist($byId[$row['id']]);
        }
        foreach ($rows as $row) {
            foreach ($row['connections'] as $id) {
                $byId[$row['id']]->connect($byId[$id] ?? throw new RuntimeException("Passive {$row['id']} connects to unknown node $id."));
            }
        }

        return $byId;
    }

    /**
     * @param array<string, mixed> $row
     * @param array<string, Item> $items
     * @param array<int, Passive> $passives
     */
    private function build(array $row, array $items, array $passives): void
    {
        $build = new Build(
            $row['slug'],
            $row['title'],
            $row['characterClass'],
            $row['ascendancy'],
            $row['tags'],
            $row['easeRating'],
            $row['clearRating'],
            $row['bossRating'],
            $row['reviewedPatch'],
            $row['reviewedLeague'],
            new DateTimeImmutable($row['reviewedOn']),
            $row['outdated'],
            $row['removedItems'],
            $row['removedPassives'],
        );
        foreach ($row['items'] as $slug) {
            $build->addItem($items[$slug] ?? throw new RuntimeException("Build {$row['slug']} uses unknown item $slug."));
        }
        foreach ($row['passives'] as $id) {
            $build->addPassive($passives[$id] ?? throw new RuntimeException("Build {$row['slug']} uses unknown passive $id."));
        }
        $this->entities->persist($build);
    }

    /** @return array<array-key, mixed> */
    private function read(string $directory, string $name): array
    {
        $file = "$directory/$name.json";
        $json = is_file($file) ? file_get_contents($file) : false;
        if ($json === false) {
            throw new RuntimeException("Missing data file: $file");
        }
        $rows = json_decode($json, true, flags: JSON_THROW_ON_ERROR);
        if (! is_array($rows) || $rows === []) {
            throw new RuntimeException("Empty data file: $file");
        }

        return $rows;
    }
}
