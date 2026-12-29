<?php

declare(strict_types=1);

namespace Grimoire\Factory;

use Doctrine\ORM\EntityManager;
use Grimoire\Import\Importer;
use Laminas\ServiceManager\Factory\FactoryInterface;
use Psr\Container\ContainerInterface;
use Symfony\Contracts\Cache\TagAwareCacheInterface;

final class ImporterFactory implements FactoryInterface
{
    public function __invoke(ContainerInterface $container, $requestedName, ?array $options = null): Importer
    {
        return new Importer($container->get(EntityManager::class), $container->get(TagAwareCacheInterface::class));
    }
}
