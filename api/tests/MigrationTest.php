<?php

declare(strict_types=1);

namespace GrimoireTest;

use Doctrine\DBAL\Platforms\AbstractMySQLPlatform;
use Doctrine\Migrations\Configuration\EntityManager\ExistingEntityManager;
use Doctrine\Migrations\Configuration\Migration\PhpFile;
use Doctrine\Migrations\DependencyFactory;
use Doctrine\Migrations\MigratorConfiguration;
use Doctrine\ORM\Tools\SchemaTool;

/** The migrations are written for MySQL, so this test needs TEST_DATABASE_URL. */
final class MigrationTest extends ApiTestCase
{
    public function testMigrationsCreateExactlyTheTablesTheEntitiesNeed(): void
    {
        $entities = $this->entities();
        if (! $entities->getConnection()->getDatabasePlatform() instanceof AbstractMySQLPlatform) {
            self::markTestSkipped('Set TEST_DATABASE_URL to a MySQL database to run this test.');
        }

        $schema   = new SchemaTool($entities);
        $metadata = $entities->getMetadataFactory()->getAllMetadata();
        $schema->dropDatabase();

        $migrations = DependencyFactory::fromEntityManager(new PhpFile(dirname(__DIR__) . '/config/migrations.php'), new ExistingEntityManager($entities));
        $migrations->getMetadataStorage()->ensureInitialized();
        $latest = $migrations->getVersionAliasResolver()->resolveVersionAlias('latest');
        $plan   = $migrations->getMigrationPlanCalculator()->getPlanUntilVersion($latest);
        $migrations->getMigrator()->migrate($plan, new MigratorConfiguration());

        // The only extra table is the one Doctrine uses to remember which migrations ran.
        self::assertSame(['DROP TABLE migration_version'], $schema->getUpdateSchemaSql($metadata));
    }
}
