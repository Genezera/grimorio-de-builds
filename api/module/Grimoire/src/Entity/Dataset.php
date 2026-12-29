<?php

declare(strict_types=1);

namespace Grimoire\Entity;

use DateTimeImmutable;
use Doctrine\ORM\Mapping as ORM;

/** Which league and patch the imported data belongs to. The table always has one row. */
#[ORM\Entity]
#[ORM\Table(name: 'dataset')]
class Dataset
{
    #[ORM\Id]
    #[ORM\Column]
    private int $id = 1;

    public function __construct(
        #[ORM\Column(length: 80)]
        private string $league,
        #[ORM\Column(length: 20)]
        private string $patch,
        #[ORM\Column(type: 'date_immutable')]
        private DateTimeImmutable $gameDataOn,
        #[ORM\Column(type: 'date_immutable')]
        private DateTimeImmutable $pricesOn,
    ) {
    }

    /** @return array<string, string> */
    public function toArray(): array
    {
        return [
            'league'       => $this->league,
            'patch'        => $this->patch,
            'game_data_on' => $this->gameDataOn->format('Y-m-d'),
            'prices_on'    => $this->pricesOn->format('Y-m-d'),
        ];
    }
}
