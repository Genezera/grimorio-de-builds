<?php

declare(strict_types=1);

namespace Grimoire;

use Doctrine\ORM\EntityManager;
use Laminas\Router\Http\Literal;
use Laminas\Router\Http\Segment;
use Symfony\Contracts\Cache\TagAwareCacheInterface;

/** /api/<resource> lists, /api/<resource>/<id> shows one. */
$resource = static fn (string $path, string $controller, string $id): array => [
    'type'          => Literal::class,
    'options'       => ['route' => $path, 'defaults' => ['controller' => $controller, 'action' => 'list']],
    'may_terminate' => true,
    'child_routes'  => [
        'show' => [
            'type'    => Segment::class,
            'options' => ['route' => '/:id', 'constraints' => ['id' => $id], 'defaults' => ['action' => 'show']],
        ],
    ],
];

return [
    'router' => [
        'routes' => [
            'home' => [
                'type'    => Literal::class,
                'options' => ['route' => '/api', 'defaults' => ['controller' => Controller\HomeController::class, 'action' => 'endpoints']],
            ],
            'builds'   => $resource('/api/builds', Controller\BuildController::class, '[a-z0-9-]+'),
            'items'    => $resource('/api/items', Controller\ItemController::class, '[a-z0-9-]+'),
            'passives' => $resource('/api/passives', Controller\PassiveController::class, '[0-9]{1,9}'),
        ],
    ],
    'controllers' => [
        'factories' => [
            Controller\HomeController::class    => Factory\ControllerFactory::class,
            Controller\BuildController::class   => Factory\ControllerFactory::class,
            Controller\ItemController::class    => Factory\ControllerFactory::class,
            Controller\PassiveController::class => Factory\ControllerFactory::class,
        ],
    ],
    'service_manager' => [
        'factories' => [
            EntityManager::class          => Factory\EntityManagerFactory::class,
            TagAwareCacheInterface::class => Factory\CacheFactory::class,
            Import\Importer::class        => Factory\ImporterFactory::class,
        ],
    ],
];
