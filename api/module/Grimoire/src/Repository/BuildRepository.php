<?php

declare(strict_types=1);

namespace Grimoire\Repository;

use Doctrine\ORM\EntityRepository;
use Grimoire\Entity\Build;
use Grimoire\Http\Query;

/** @extends EntityRepository<Build> */
final class BuildRepository extends EntityRepository
{
    public const FILTERS = ['q', 'class', 'ascendancy', 'tag', 'outdated', 'item', 'passive'];
    public const SORTS   = ['title' => 'b.title', 'ease' => 'b.easeRating', 'clear' => 'b.clearRating', 'boss' => 'b.bossRating'];

    /** @return Page<object> */
    public function search(Query $filters, string $sort, string $direction, int $page, int $size): Page
    {
        $query = $this->createQueryBuilder('b')->orderBy(self::SORTS[$sort], $direction)->addOrderBy('b.slug');

        if (($text = $filters->text('q')) !== null) {
            $query->andWhere("b.title LIKE :q ESCAPE '!'")->setParameter('q', Like::contains($text));
        }
        if (($class = $filters->text('class')) !== null) {
            $query->andWhere('b.characterClass = :class')->setParameter('class', $class);
        }
        if (($ascendancy = $filters->text('ascendancy')) !== null) {
            $query->andWhere('b.ascendancy = :ascendancy')->setParameter('ascendancy', $ascendancy);
        }
        if (($tag = $filters->text('tag')) !== null) {
            // Tags are a lowercase JSON list such as ["crit","spear"]: the quotes make the search match a whole tag.
            $query->andWhere("b.tags LIKE :tag ESCAPE '!'")->setParameter('tag', Like::contains('"' . mb_strtolower($tag) . '"'));
        }
        if (($outdated = $filters->bool('outdated')) !== null) {
            $query->andWhere('b.outdated = :outdated')->setParameter('outdated', $outdated);
        }
        if (($item = $filters->text('item')) !== null) {
            $query->innerJoin('b.items', 'i')->andWhere('i.slug = :item')->setParameter('item', $item);
        }
        if (($passive = $filters->int('passive', 1, 999_999_999)) !== null) {
            $query->innerJoin('b.passives', 'p')->andWhere('p.id = :passive')->setParameter('passive', $passive);
        }

        return Page::of($query, $page, $size);
    }
}
