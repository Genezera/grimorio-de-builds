<?php

declare(strict_types=1);

namespace GrimoireTest;

use Grimoire\Import\Importer;
use RuntimeException;

final class ImportTest extends ApiTestCase
{
    public function testImportingTwiceDoesNotDuplicateAnything(): void
    {
        $this->services->get(Importer::class)->import(__DIR__ . '/fixtures');

        self::assertSame(5, $this->json('/api/items')['meta']['total']);
        self::assertSame(2, $this->json('/api/builds')['meta']['total']);
    }

    public function testABrokenFileKeepsThePreviousData(): void
    {
        $folder = sys_get_temp_dir() . '/grimoire-' . bin2hex(random_bytes(4));
        mkdir($folder);
        foreach (['dataset', 'items', 'passives', 'builds'] as $name) {
            copy(__DIR__ . "/fixtures/$name.json", "$folder/$name.json");
        }
        file_put_contents("$folder/items.json", '[{"slug":"x","name":"X","kind":"base","itemClass":null,"base":null,"level":1,"mods":[],"price":null}]');

        try {
            $this->services->get(Importer::class)->import($folder);
            self::fail('The import should have refused a build with an unknown item.');
        } catch (RuntimeException $error) {
            self::assertStringContainsString('unknown item', $error->getMessage());
        } finally {
            array_map(unlink(...), glob("$folder/*") ?: []);
            rmdir($folder);
        }

        $count = $this->entities()->getConnection()->fetchOne('SELECT COUNT(*) FROM item');
        self::assertSame(5, (int) $count);
    }

    public function testTheRealFilesOfTheSiteCanBeImported(): void
    {
        $count = $this->services->get(Importer::class)->import(dirname(__DIR__) . '/data');

        self::assertGreaterThanOrEqual(13, $count['builds']);
        self::assertGreaterThan(2000, $count['items']);
        self::assertGreaterThan(5000, $count['passives']);
        self::assertSame($count['passives'], $this->json('/api/passives')['meta']['total']);
    }
}
