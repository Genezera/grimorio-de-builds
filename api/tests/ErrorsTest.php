<?php

declare(strict_types=1);

namespace GrimoireTest;

use PHPUnit\Framework\Attributes\DataProvider;

final class ErrorsTest extends ApiTestCase
{
    #[DataProvider('badRequests')]
    public function testRefusesWrongFiltersWithAClearMessage(string $address, string $message): void
    {
        $error = $this->json($address, 400)['error'];

        self::assertSame(400, $error['status']);
        self::assertStringContainsString($message, $error['message']);
    }

    /** @return iterable<string, array{string, string}> */
    public static function badRequests(): iterable
    {
        yield 'unknown filter' => ['/api/items?colour=red', 'Unknown filter "colour"'];
        yield 'filter on a single record' => ['/api/items/iron-hat?q=a', 'Unknown filter "q"'];
        yield 'unknown option' => ['/api/passives?type=huge', 'must be one of: small'];
        yield 'unknown sort' => ['/api/builds?sort=id;drop', 'must be one of: title'];
        yield 'page zero' => ['/api/builds?page=0', 'from 1 to 10000'];
        yield 'page too big' => ['/api/builds?per_page=101', 'from 1 to 100'];
        yield 'not a number' => ['/api/items?min_level=ten', 'whole number'];
        yield 'empty text' => ['/api/items?q=', '1 to 80 characters'];
        yield 'list instead of text' => ['/api/items?q[]=a', '1 to 80 characters'];
        yield 'not a boolean' => ['/api/builds?outdated=1', 'must be one of: true, false'];
    }

    public function testMissingRecordsAndAddresses(): void
    {
        self::assertSame('Build "nope" was not found.', $this->json('/api/builds/nope', 404)['error']['message']);
        self::assertSame('Passive "777" was not found.', $this->json('/api/passives/777', 404)['error']['message']);
        self::assertStringContainsString('See /api', $this->json('/api/nope', 404)['error']['message']);
    }

    public function testTheApiIsReadOnly(): void
    {
        foreach (['POST', 'PUT', 'PATCH', 'DELETE'] as $method) {
            $response = $this->request('/api/builds', $method);
            self::assertSame(405, $response->getStatusCode());
            self::assertStringContainsString('Allow: GET, HEAD', $response->getHeaders()->toString());
        }
    }

    public function testAServerErrorDoesNotShowInternalDetails(): void
    {
        $log = (string) tempnam(sys_get_temp_dir(), 'log');
        $old = (string) ini_set('error_log', $log);
        $this->entities()->getConnection()->executeStatement('DROP TABLE dataset');

        try {
            self::assertSame('Something went wrong on the server.', $this->json('/api', 500)['error']['message']);
            self::assertStringContainsString('dataset', (string) file_get_contents($log));
        } finally {
            ini_set('error_log', $old);
            unlink($log);
        }
    }
}
