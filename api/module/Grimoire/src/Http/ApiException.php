<?php

declare(strict_types=1);

namespace Grimoire\Http;

use RuntimeException;

/** An error the visitor can understand and fix. Module::errorAsJson() turns it into the JSON answer. */
final class ApiException extends RuntimeException
{
    private function __construct(public readonly int $status, string $message)
    {
        parent::__construct($message);
    }

    public static function badRequest(string $message): self
    {
        return new self(400, $message);
    }

    public static function notFound(string $message): self
    {
        return new self(404, $message);
    }

    public static function methodNotAllowed(): self
    {
        return new self(405, 'This API is read-only: use GET.');
    }
}
