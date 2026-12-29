<?php

declare(strict_types=1);

namespace Grimoire\Repository;

use Doctrine\ORM\QueryBuilder;
use Doctrine\ORM\Tools\Pagination\Paginator;

/**
 * One page of a list, plus how many rows exist in total.
 *
 * @template T of object
 */
final class Page
{
    /** @param list<T> $rows */
    private function __construct(public readonly array $rows, public readonly int $total, public readonly int $number, public readonly int $size)
    {
    }

    /** @return self<object> */
    public static function of(QueryBuilder $query, int $number, int $size): self
    {
        $query->setFirstResult(($number - 1) * $size)->setMaxResults($size);
        $paginator = new Paginator($query, fetchJoinCollection: false);

        return new self(array_values(iterator_to_array($paginator)), count($paginator), $number, $size);
    }

    /** @return array<string, int> */
    public function meta(): array
    {
        return ['page' => $this->number, 'per_page' => $this->size, 'total' => $this->total, 'pages' => (int) ceil($this->total / $this->size)];
    }
}
