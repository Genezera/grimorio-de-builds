<?php

declare(strict_types=1);

namespace Grimoire\Controller;

use Grimoire\Entity\Build;
use Grimoire\Repository\BuildRepository;
use Laminas\Http\PhpEnvironment\Response;

final class BuildController extends ApiController
{
    public function listAction(): Response
    {
        $repository = $this->entities->getRepository(Build::class);

        return $this->answer(fn (): array => $this->list(BuildRepository::FILTERS, BuildRepository::SORTS, $repository->search(...)));
    }

    public function showAction(): Response
    {
        return $this->answer(fn (): array => $this->one(Build::class, ['slug' => $this->params('id')], 'Build'));
    }
}
