<?php

declare(strict_types=1);

namespace Grimoire\Factory;

use Doctrine\ORM\EntityManager;
use Grimoire\Controller\ApiController;
use Laminas\ServiceManager\Factory\FactoryInterface;
use Psr\Container\ContainerInterface;
use Symfony\Contracts\Cache\TagAwareCacheInterface;

/** Every controller needs the same two services, so one factory creates them all. */
final class ControllerFactory implements FactoryInterface
{
    /** @param class-string<ApiController> $requestedName */
    public function __invoke(ContainerInterface $container, $requestedName, ?array $options = null): ApiController
    {
        return new $requestedName($container->get(EntityManager::class), $container->get(TagAwareCacheInterface::class));
    }
}
