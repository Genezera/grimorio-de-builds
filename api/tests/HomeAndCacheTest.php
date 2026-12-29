<?php

declare(strict_types=1);

namespace GrimoireTest;

use Grimoire\Import\Importer;

final class HomeAndCacheTest extends ApiTestCase
{
    public function testHomeListsTheEndpointsAndTheGggNotice(): void
    {
        $home = $this->json('/api');

        self::assertSame("This product isn't affiliated with or endorsed by Grinding Gear Games in any way.", $home['notice']);
        self::assertSame(['/api/builds', '/api/items', '/api/passives'], array_keys($home['endpoints']));
    }

    public function testRepeatedRequestsComeFromTheCacheUntilTheNextImport(): void
    {
        self::assertSame('MISS', $this->cacheHeader('/api/builds?class=Witch&page=1'));
        self::assertSame('HIT', $this->cacheHeader('/api/builds?page=1&class=Witch'), 'the order of the filters does not matter');
        self::assertSame('MISS', $this->cacheHeader('/api/builds?class=Huntress&page=1'));

        $this->services->get(Importer::class)->import(__DIR__ . '/fixtures');

        self::assertSame('MISS', $this->cacheHeader('/api/builds?class=Witch&page=1'));
    }

    private function cacheHeader(string $address): string
    {
        preg_match('/^X-Cache: (\w+)/m', $this->request($address)->getHeaders()->toString(), $match);

        return $match[1] ?? '';
    }
}
