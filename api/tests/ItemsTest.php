<?php

declare(strict_types=1);

namespace GrimoireTest;

final class ItemsTest extends ApiTestCase
{
    public function testFilters(): void
    {
        self::assertSame(['Iron Hat', 'Iron Ring'], $this->column('/api/items?kind=base', 'name'));
        self::assertSame(['Iron Hat', 'Sun Crown'], $this->column('/api/items?class=Helmet', 'name'));
        self::assertSame(['Moon Ring', 'Star_Belt 50%'], $this->column('/api/items?min_level=40&max_level=60', 'name'));
        self::assertSame(['Moon Ring', 'Sun Crown'], $this->column('/api/items?build=comet', 'name'));
        self::assertSame(['Iron Hat', 'Iron Ring'], $this->column('/api/items?q=iron', 'name'));
    }

    public function testSearchTreatsWildcardsAsPlainText(): void
    {
        self::assertSame(['Star_Belt 50%'], $this->column('/api/items?q=%25', 'name'));
        self::assertSame(['Star_Belt 50%'], $this->column('/api/items?q=_', 'name'));
        self::assertSame([], $this->column('/api/items?q=!', 'name'));
    }

    public function testSortsByLevel(): void
    {
        self::assertSame([1, 12, 40, 60, 80], $this->column('/api/items?sort=level', 'level'));
    }

    public function testSortingByPriceLeavesOutItemsWithoutPrice(): void
    {
        self::assertSame(['Moon Ring', 'Sun Crown'], $this->column('/api/items?sort=price&order=desc', 'name'));
    }

    public function testPages(): void
    {
        $answer = $this->json('/api/items?per_page=2&page=3');

        self::assertSame(['Sun Crown'], array_column($answer['data'], 'name'));
        self::assertSame(['page' => 3, 'per_page' => 2, 'total' => 5, 'pages' => 3], array_slice($answer['meta'], 0, 4));
        self::assertSame([], $this->column('/api/items?per_page=2&page=4', 'name'));
    }

    public function testShowsModsPriceAndTheBuildsThatUseIt(): void
    {
        $item = $this->json('/api/items/unique-moon-ring')['data'];

        self::assertSame(['+5 to Mana', '100% fun'], $item['mods']);
        self::assertEquals(['amount' => 3, 'currency' => 'divine', 'listings' => 2], $item['price']);
        self::assertSame(['spear', 'comet'], array_column($item['builds'], 'slug'));
        self::assertNull($this->json('/api/items/iron-hat')['data']['price']);
    }
}
