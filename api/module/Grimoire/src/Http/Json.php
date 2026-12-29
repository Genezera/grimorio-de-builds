<?php

declare(strict_types=1);

namespace Grimoire\Http;

use Laminas\Http\PhpEnvironment\Response;

/** The "view" of this MVC application: every answer, success or error, is written here. */
final class Json
{
    /** @param array<string, mixed> $body */
    public static function write(Response $response, array $body, int $status = 200): Response
    {
        $response->setStatusCode($status);
        $response->setContent(json_encode($body, JSON_THROW_ON_ERROR | JSON_INVALID_UTF8_SUBSTITUTE | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES));
        $response->getHeaders()->addHeaders([
            'Content-Type'                => 'application/json; charset=utf-8',
            'Access-Control-Allow-Origin' => '*',
            'X-Content-Type-Options'      => 'nosniff',
        ]);

        return $response;
    }
}
