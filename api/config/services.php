<?php

declare(strict_types=1);

/** Addresses of the services the API talks to. They come from the environment, so no password lives in the code. */
return [
    'grimoire' => [
        'database_url' => getenv('DATABASE_URL') ?: 'sqlite:///:memory:',
        'redis_url'    => getenv('REDIS_URL') ?: null,
        'data_dir'     => dirname(__DIR__) . '/data',
    ],
];
