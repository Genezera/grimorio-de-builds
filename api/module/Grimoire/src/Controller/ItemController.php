<?php

declare(strict_types=1);

namespace Grimoire\Controller;

use Grimoire\Entity\Item;
use Grimoire\Repository\ItemRepository;
use Laminas\Http\PhpEnvironment\Response;

final class ItemController extends ApiController
{
    public function listAction(): Response
    {
        $repository = $this->entities->getRepository(Item::class);

        return $this->answer(fn (): array => $this->list(ItemRepository::FILTERS, ItemRepository::SORTS, $repository->search(...)));
    }

    public function showAction(): Response
    {
        return $this->answer(fn (): array => $this->one(Item::class, ['slug' => $this->params('id')], 'Item'));
    }
}
