<?php

declare(strict_types=1);

return [
    'modules' => ['Laminas\Router', 'Grimoire'],
    'module_listener_options' => [
        'config_glob_paths' => [__DIR__ . '/services.php'],
        'use_laminas_loader' => false,
    ],
];
