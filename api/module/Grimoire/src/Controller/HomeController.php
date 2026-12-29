<?php

declare(strict_types=1);

namespace Grimoire\Controller;

use Grimoire\Repository\BuildRepository;
use Grimoire\Repository\ItemRepository;
use Grimoire\Repository\PassiveRepository;
use Laminas\Http\PhpEnvironment\Response;

/** GET /api: what the API offers and which game data it holds. */
final class HomeController extends ApiController
{
    public function endpointsAction(): Response
    {
        return $this->answer(function (): array {
            $this->refuseFilters();

            return [
                'name'      => 'Build Grimoire API',
                'notice'    => "This product isn't affiliated with or endorsed by Grinding Gear Games in any way.",
                'dataset'   => $this->dataset(),
                'endpoints' => [
                    '/api/builds'   => ['filters' => BuildRepository::FILTERS, 'sort' => array_keys(BuildRepository::SORTS)],
                    '/api/items'    => ['filters' => ItemRepository::FILTERS, 'sort' => array_keys(ItemRepository::SORTS)],
                    '/api/passives' => ['filters' => PassiveRepository::FILTERS, 'sort' => array_keys(PassiveRepository::SORTS)],
                ],
            ];
        });
    }
}
