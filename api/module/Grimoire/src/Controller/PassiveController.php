<?php

declare(strict_types=1);

namespace Grimoire\Controller;

use Grimoire\Entity\Passive;
use Grimoire\Repository\PassiveRepository;
use Laminas\Http\PhpEnvironment\Response;

final class PassiveController extends ApiController
{
    public function listAction(): Response
    {
        $repository = $this->entities->getRepository(Passive::class);

        return $this->answer(fn (): array => $this->list(PassiveRepository::FILTERS, PassiveRepository::SORTS, $repository->search(...)));
    }

    public function showAction(): Response
    {
        return $this->answer(fn (): array => $this->one(Passive::class, ['id' => $this->params('id')], 'Passive'));
    }
}
