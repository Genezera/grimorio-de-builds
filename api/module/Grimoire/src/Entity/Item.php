<?php

declare(strict_types=1);

namespace Grimoire\Entity;

use Doctrine\Common\Collections\ArrayCollection;
use Doctrine\Common\Collections\Collection;
use Doctrine\ORM\Mapping as ORM;
use Grimoire\Repository\ItemRepository;

/** A unique item or a base type. */
#[ORM\Entity(repositoryClass: ItemRepository::class)]
#[ORM\Table(name: 'item')]
#[ORM\Index(name: 'item_filters', columns: ['kind', 'item_class', 'level'])]
class Item
{
    public const KINDS = ['unique', 'base'];

    #[ORM\Id]
    #[ORM\GeneratedValue]
    #[ORM\Column]
    private ?int $id = null;

    /** @var Collection<int, Build> */
    #[ORM\ManyToMany(targetEntity: Build::class, mappedBy: 'items')]
    #[ORM\OrderBy(['title' => 'ASC'])]
    private Collection $builds;

    /** @param list<string> $mods */
    public function __construct(
        #[ORM\Column(length: 120, unique: true)]
        private string $slug,
        #[ORM\Column(length: 120)]
        private string $name,
        #[ORM\Column(length: 10)]
        private string $kind,
        #[ORM\Column(name: 'item_class', length: 40, nullable: true)]
        private ?string $itemClass,
        #[ORM\Column(name: 'base_name', length: 120, nullable: true)]
        private ?string $base,
        #[ORM\Column]
        private int $level,
        #[ORM\Column(type: 'json')]
        private array $mods,
        #[ORM\Column(nullable: true)]
        private ?float $priceAmount,
        #[ORM\Column(length: 20, nullable: true)]
        private ?string $priceCurrency,
        #[ORM\Column(nullable: true)]
        private ?int $priceListings,
    ) {
        $this->builds = new ArrayCollection();
    }

    /** @return array<string, mixed> */
    public function toSummary(): array
    {
        return [
            'slug'  => $this->slug,
            'name'  => $this->name,
            'kind'  => $this->kind,
            'class' => $this->itemClass,
            'base'  => $this->base,
            'level' => $this->level,
            'price' => $this->priceAmount === null ? null : [
                'amount'   => $this->priceAmount,
                'currency' => $this->priceCurrency,
                'listings' => $this->priceListings,
            ],
        ];
    }

    /** @return array<string, mixed> */
    public function toArray(): array
    {
        return $this->toSummary() + [
            'mods'   => $this->mods,
            'builds' => array_values($this->builds->map(static fn (Build $build): array => $build->toLink())->toArray()),
        ];
    }
}
