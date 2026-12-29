<?php

declare(strict_types=1);

namespace GrimoireTest;

final class PassivesTest extends ApiTestCase
{
    public function testFilters(): void
    {
        self::assertSame([3, 5], $this->column('/api/passives?type=notable', 'id'));
        self::assertSame([5], $this->column('/api/passives?ascendancy=Infernalist', 'id'));
        self::assertSame([2, 3, 5], $this->column('/api/passives?build=comet&sort=id', 'id'));
    }

    public function testSortsByName(): void
    {
        self::assertSame(['Blood Pact', 'Deep Well', 'Flame Heart', 'Mana Flow', 'WITCH'], $this->column('/api/passives', 'name'));
    }

    public function testSearchLooksAtNamesAndStats(): void
    {
        self::assertSame([2, 3, 4], $this->column('/api/passives?q=mana&sort=id', 'id'));
        self::assertSame([3], $this->column('/api/passives?q=well', 'id'));
        self::assertSame([3], $this->column('/api/passives?q=mana&type=notable', 'id'));
    }

    public function testShowsNeighboursInBothDirectionsWithoutRepeats(): void
    {
        self::assertSame([['id' => 1, 'name' => 'WITCH'], ['id' => 3, 'name' => 'Deep Well']], $this->json('/api/passives/2')['data']['connections']);
        self::assertSame([2], array_column($this->json('/api/passives/3')['data']['connections'], 'id'));
    }
}
