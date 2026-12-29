<?php

declare(strict_types=1);

namespace GrimoireTest;

use Doctrine\ORM\EntityManager;
use Doctrine\ORM\Tools\SchemaTool;
use Grimoire\Import\Importer;
use Laminas\Http\PhpEnvironment\Request;
use Laminas\Http\PhpEnvironment\Response;
use Laminas\Mvc\Application;
use Laminas\Mvc\MvcEvent;
use Laminas\ServiceManager\ServiceManager;
use Laminas\Stdlib\Parameters;
use PHPUnit\Framework\TestCase;

/**
 * Starts the real application with an empty database and the small files of tests/fixtures.
 *
 * SQLite in memory by default. Set TEST_DATABASE_URL to run the same tests on MySQL; that database is wiped by every test.
 */
abstract class ApiTestCase extends TestCase
{
    protected ServiceManager $services;

    protected function setUp(): void
    {
        // The tests erase their database, so the real addresses are replaced before the application reads them.
        putenv('DATABASE_URL=' . (getenv('TEST_DATABASE_URL') ?: 'sqlite:///:memory:'));
        putenv('REDIS_URL');
        $this->services = Application::init(require dirname(__DIR__) . '/config/application.config.php')->getServiceManager();

        $entities = $this->entities();
        $schema   = new SchemaTool($entities);
        $schema->dropDatabase();
        $schema->createSchema($entities->getMetadataFactory()->getAllMetadata());
        $this->services->get(Importer::class)->import(__DIR__ . '/fixtures');
    }

    protected function tearDown(): void
    {
        $this->entities()->getConnection()->close();
    }

    protected function entities(): EntityManager
    {
        return $this->services->get(EntityManager::class);
    }

    /** Sends a request through routing, controller and error handling, exactly like public/index.php. */
    protected function request(string $address, string $method = 'GET'): Response
    {
        $request = new Request();
        $request->setMethod($method);
        $request->setUri('http://localhost' . $address);
        parse_str((string) parse_url($address, PHP_URL_QUERY), $query);
        $request->setQuery(new Parameters($query));

        // A fresh event for every request, so nothing is left over from the previous one.
        $application = $this->services->get('Application');
        $event       = (new MvcEvent())->setApplication($application)->setRouter($this->services->get('Router'));
        $event->setTarget($application);
        $event->setRequest($request)->setResponse(new Response());

        $events = $application->getEventManager();
        $stop   = static fn (mixed $result): bool => $result instanceof Response;
        foreach (['route', 'dispatch'] as $step) {
            $event->setName($step);
            $event->stopPropagation(false);
            $result = $events->triggerEventUntil($stop, $event);
            if ($result->stopped() && $result->last() instanceof Response) {
                return $result->last();
            }
        }
        self::fail("No answer for $address");
    }

    /** @return array<string, mixed> */
    protected function json(string $address, int $status = 200): array
    {
        $response = $this->request($address);
        self::assertSame($status, $response->getStatusCode(), $response->getContent());

        return json_decode($response->getContent(), true, flags: JSON_THROW_ON_ERROR);
    }

    /** @return list<mixed> the chosen field of every row in a list */
    protected function column(string $address, string $field): array
    {
        return array_column($this->json($address)['data'], $field);
    }
}
