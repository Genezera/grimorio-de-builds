<?php

declare(strict_types=1);

namespace Grimoire\Entity;

use DateTimeImmutable;
use Doctrine\Common\Collections\ArrayCollection;
use Doctrine\Common\Collections\Collection;
use Doctrine\ORM\Mapping as ORM;
use Grimoire\Repository\BuildRepository;

/** One guide of the site, with the uniques it uses and its final passive tree. */
#[ORM\Entity(repositoryClass: BuildRepository::class)]
#[ORM\Table(name: 'build')]
class Build
{
    #[ORM\Id]
    #[ORM\GeneratedValue]
    #[ORM\Column]
    private ?int $id = null;

    /** @var Collection<int, Item> */
    #[ORM\ManyToMany(targetEntity: Item::class, inversedBy: 'builds')]
    #[ORM\JoinTable(name: 'build_item')]
    #[ORM\JoinColumn(onDelete: 'CASCADE')]
    #[ORM\InverseJoinColumn(onDelete: 'CASCADE')]
    #[ORM\OrderBy(['level' => 'ASC', 'name' => 'ASC'])]
    private Collection $items;

    /** @var Collection<int, Passive> */
    #[ORM\ManyToMany(targetEntity: Passive::class, inversedBy: 'builds')]
    #[ORM\JoinTable(name: 'build_passive')]
    #[ORM\JoinColumn(onDelete: 'CASCADE')]
    #[ORM\InverseJoinColumn(onDelete: 'CASCADE')]
    #[ORM\OrderBy(['id' => 'ASC'])]
    private Collection $passives;

    /**
     * @param list<string> $tags
     * @param list<string> $removedItems
     * @param list<array{id: int, name: string}> $removedPassives
     */
    public function __construct(
        #[ORM\Column(length: 60, unique: true)]
        private string $slug,
        #[ORM\Column(length: 120)]
        private string $title,
        #[ORM\Column(length: 40)]
        private string $characterClass,
        #[ORM\Column(length: 40)]
        private string $ascendancy,
        #[ORM\Column(type: 'json')]
        private array $tags,
        #[ORM\Column]
        private int $easeRating,
        #[ORM\Column]
        private int $clearRating,
        #[ORM\Column]
        private int $bossRating,
        #[ORM\Column(length: 20)]
        private string $reviewedPatch,
        #[ORM\Column(length: 80)]
        private string $reviewedLeague,
        #[ORM\Column(type: 'date_immutable')]
        private DateTimeImmutable $reviewedOn,
        /** True when the game has moved to another patch series since the last review. */
        #[ORM\Column]
        private bool $outdated,
        #[ORM\Column(type: 'json')]
        private array $removedItems,
        #[ORM\Column(type: 'json')]
        private array $removedPassives,
    ) {
        $this->items    = new ArrayCollection();
        $this->passives = new ArrayCollection();
    }

    public function addItem(Item $item): void
    {
        $this->items->add($item);
    }

    public function addPassive(Passive $passive): void
    {
        $this->passives->add($passive);
    }

    /** @return array{slug: string, title: string} */
    public function toLink(): array
    {
        return ['slug' => $this->slug, 'title' => $this->title];
    }

    /** @return array<string, mixed> */
    public function toSummary(): array
    {
        return [
            'slug'       => $this->slug,
            'title'      => $this->title,
            'class'      => $this->characterClass,
            'ascendancy' => $this->ascendancy,
            'tags'       => $this->tags,
            'ratings'    => ['ease' => $this->easeRating, 'clear' => $this->clearRating, 'boss' => $this->bossRating],
            'review'     => [
                'patch'    => $this->reviewedPatch,
                'league'   => $this->reviewedLeague,
                'date'     => $this->reviewedOn->format('Y-m-d'),
                'outdated' => $this->outdated,
            ],
        ];
    }

    /** @return array<string, mixed> */
    public function toArray(): array
    {
        return $this->toSummary() + [
            'items'            => array_values($this->items->map(static fn (Item $item): array => $item->toSummary())->toArray()),
            'passives'         => array_values($this->passives->map(static fn (Passive $node): array => $node->toSummary())->toArray()),
            'removed_items'    => $this->removedItems,
            'removed_passives' => $this->removedPassives,
        ];
    }
}
