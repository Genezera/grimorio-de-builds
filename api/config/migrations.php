<?php

declare(strict_types=1);

return [
    'migrations_paths' => ['Grimoire\Migration' => dirname(__DIR__) . '/migrations'],
    'table_storage'    => ['table_name' => 'migration_version'],
];
