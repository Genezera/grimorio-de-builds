<?php

declare(strict_types=1);

namespace GrimoireTest;

use Grimoire\Entity\Item;
use Grimoire\Entity\Passive;

/** docs/openapi.json is written by hand, so this keeps it from drifting away from the code. */
final class DocumentationTest extends ApiTestCase
{
    public function testEveryFilterAndFieldIsDocumented(): void
    {
        $docs    = json_decode((string) file_get_contents(dirname(__DIR__) . '/docs/openapi.json'), true, flags: JSON_THROW_ON_ERROR);
        $schemas = $docs['components']['schemas'];
        $home    = $this->json('/api');

        self::assertSame(Item::KINDS, $schemas['Item']['properties']['kind']['enum']);
        self::assertSame(Passive::TYPES, $schemas['Passive']['properties']['type']['enum']);

        foreach (['builds' => ['Build', 'comet'], 'items' => ['Item', 'unique-moon-ring'], 'passives' => ['Passive', '2']] as $resource => [$schema, $id]) {
            $parameters = array_column($docs['paths']["/api/$resource"]['get']['parameters'], null, 'name');
            $endpoint   = $home['endpoints']["/api/$resource"];

            self::assertSame([...$endpoint['filters'], 'sort', 'order', 'page', 'per_page'], array_keys($parameters));
            self::assertSame($endpoint['sort'], $parameters['sort']['schema']['enum']);
            self::assertSame(array_keys($schemas[$schema]['properties']), array_keys($this->json("/api/$resource")['data'][0]));
            self::assertSame(array_keys($schemas["{$schema}Detail"]['properties']), array_keys($this->json("/api/$resource/$id")['data']));
        }
    }
}
