<?php

declare(strict_types=1);

namespace Grimoire\Repository;

use Doctrine\ORM\EntityRepository;
use Grimoire\Entity\Item;
use Grimoire\Http\Query;

/** @extends EntityRepository<Item> */
final class ItemRepository extends EntityRepository
{
    public const FILTERS = ['q', 'kind', 'class', 'min_level', 'max_level', 'build'];
    public const SORTS   = ['name' => 'i.name', 'level' => 'i.level', 'price' => 'i.priceAmount'];

    /** @return Page<object> */
    public function search(Query $filters, string $sort, string $direction, int $page, int $size): Page
    {
        $query = $this->createQueryBuilder('i')->orderBy(self::SORTS[$sort], $direction)->addOrderBy('i.slug');

        if (($text = $filters->text('q')) !== null) {
            $query->andWhere("i.name LIKE :q ESCAPE '!'")->setParameter('q', Like::contains($text));
        }
        if (($kind = $filters->choice('kind', Item::KINDS)) !== null) {
            $query->andWhere('i.kind = :kind')->setParameter('kind', $kind);
        }
        if (($class = $filters->text('class')) !== null) {
            $query->andWhere('i.itemClass = :class')->setParameter('class', $class);
        }
        if (($min = $filters->int('min_level', 0, 100)) !== null) {
            $query->andWhere('i.level >= :min')->setParameter('min', $min);
        }
        if (($max = $filters->int('max_level', 0, 100)) !== null) {
            $query->andWhere('i.level <= :max')->setParameter('max', $max);
        }
        if (($build = $filters->text('build')) !== null) {
            $query->innerJoin('i.builds', 'b')->andWhere('b.slug = :build')->setParameter('build', $build);
        }
        if ($sort === 'price') {
            $query->andWhere('i.priceAmount IS NOT NULL');
        }

        return Page::of($query, $page, $size);
    }
}
