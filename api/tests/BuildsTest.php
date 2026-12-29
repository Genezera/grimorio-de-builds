<?php

declare(strict_types=1);

namespace GrimoireTest;

final class BuildsTest extends ApiTestCase
{
    public function testListsBuildsByTitleWithTheDatasetTheyBelongTo(): void
    {
        $answer = $this->json('/api/builds');

        self::assertSame(['Blade Dancer', 'Comet Caster'], array_column($answer['data'], 'title'));
        self::assertSame(['page' => 1, 'per_page' => 20, 'total' => 2, 'pages' => 1, 'league' => 'Test League', 'patch' => '9.9.1', 'game_data_on' => '2026-01-02', 'prices_on' => '2026-01-03'], $answer['meta']);
    }

    public function testFiltersAndSorts(): void
    {
        self::assertSame(['spear'], $this->column('/api/builds?class=Huntress', 'slug'));
        self::assertSame(['comet'], $this->column('/api/builds?ascendancy=Infernalist', 'slug'));
        self::assertSame(['spear'], $this->column('/api/builds?outdated=true', 'slug'));
        self::assertSame(['comet'], $this->column('/api/builds?outdated=false', 'slug'));
        self::assertSame(['spear'], $this->column('/api/builds?q=danc', 'slug'));
        self::assertSame(['comet', 'spear'], $this->column('/api/builds?sort=ease', 'slug'));
        self::assertSame(['spear', 'comet'], $this->column('/api/builds?sort=clear', 'slug'));
        self::assertSame(['comet', 'spear'], $this->column('/api/builds?sort=boss&order=desc', 'slug'));
        self::assertSame(['spear', 'comet'], $this->column('/api/builds?item=unique-moon-ring', 'slug'));
        self::assertSame(['comet'], $this->column('/api/builds?passive=3', 'slug'));
    }

    public function testATagFilterMatchesTheWholeTag(): void
    {
        self::assertSame(['comet'], $this->column('/api/builds?tag=crit', 'slug'));
        self::assertSame(['comet'], $this->column('/api/builds?tag=Crit', 'slug'));
    }

    public function testShowsItemsPassivesAndWhatLeftTheGame(): void
    {
        $build = $this->json('/api/builds/spear')['data'];

        self::assertSame(['patch' => '8.0.0', 'league' => 'Old League', 'date' => '2025-05-05', 'outdated' => true], $build['review']);
        self::assertSame(['ease' => 5, 'clear' => 3, 'boss' => 2], $build['ratings']);
        self::assertSame(['Moon Ring'], array_column($build['items'], 'name'));
        self::assertSame([2], array_column($build['passives'], 'id'));
        self::assertSame(['Lost Blade'], $build['removed_items']);
        self::assertSame([['id' => 99, 'name' => 'Gone Node']], $build['removed_passives']);
    }
}
