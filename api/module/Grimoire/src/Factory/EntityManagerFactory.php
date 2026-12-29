<?php

declare(strict_types=1);

namespace Grimoire\Factory;

use Doctrine\DBAL\Configuration;
use Doctrine\DBAL\Driver\AbstractSQLiteDriver\Middleware\EnableForeignKeys;
use Doctrine\DBAL\DriverManager;
use Doctrine\DBAL\Tools\DsnParser;
use Doctrine\ORM\EntityManager;
use Doctrine\ORM\Mapping\UnderscoreNamingStrategy;
use Doctrine\ORM\ORMSetup;
use Laminas\ServiceManager\Factory\FactoryInterface;
use Psr\Container\ContainerInterface;
use Symfony\Component\Cache\Adapter\ArrayAdapter;

/** Connects Doctrine to the database in DATABASE_URL: MySQL in Docker, SQLite in memory for the quick tests. */
final class EntityManagerFactory implements FactoryInterface
{
    public function __invoke(ContainerInterface $container, $requestedName, ?array $options = null): EntityManager
    {
        $params = (new DsnParser(['mysql' => 'pdo_mysql', 'sqlite' => 'pdo_sqlite']))->parse($container->get('config')['grimoire']['database_url']);

        $dbal = new Configuration();
        if (($params['driver'] ?? null) === 'pdo_sqlite') {
            $dbal->setMiddlewares([new EnableForeignKeys()]);
        }

        // Without a cache of our own, Doctrine sees the Redis extension and tries to reach a Redis on 127.0.0.1, which Docker does not have.
        $orm = ORMSetup::createAttributeMetadataConfig([dirname(__DIR__) . '/Entity'], cache: new ArrayAdapter());
        $orm->setNamingStrategy(new UnderscoreNamingStrategy());
        $orm->enableNativeLazyObjects(true);

        return new EntityManager(DriverManager::getConnection($params, $dbal), $orm);
    }
}
