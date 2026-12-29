<?php

declare(strict_types=1);

namespace Grimoire\Repository;

use Doctrine\ORM\EntityRepository;
use Grimoire\Entity\Passive;
use Grimoire\Http\Query;

/** @extends EntityRepository<Passive> */
final class PassiveRepository extends EntityRepository
{
    public const FILTERS = ['q', 'type', 'ascendancy', 'build'];
    public const SORTS   = ['name' => 'p.name', 'id' => 'p.id'];

    /** @return Page<object> */
    public function search(Query $filters, string $sort, string $direction, int $page, int $size): Page
    {
        $query = $this->createQueryBuilder('p')->orderBy(self::SORTS[$sort], $direction)->addOrderBy('p.id');

        if (($text = $filters->text('q')) !== null) {
            $query->andWhere("p.name LIKE :q ESCAPE '!' OR p.statsText LIKE :q ESCAPE '!'")->setParameter('q', Like::contains($text));
        }
        if (($type = $filters->choice('type', Passive::TYPES)) !== null) {
            $query->andWhere('p.type = :type')->setParameter('type', $type);
        }
        if (($ascendancy = $filters->text('ascendancy')) !== null) {
            $query->andWhere('p.ascendancy = :ascendancy')->setParameter('ascendancy', $ascendancy);
        }
        if (($build = $filters->text('build')) !== null) {
            $query->innerJoin('p.builds', 'b')->andWhere('b.slug = :build')->setParameter('build', $build);
        }

        return Page::of($query, $page, $size);
    }
}
