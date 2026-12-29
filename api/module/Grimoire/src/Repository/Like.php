<?php

declare(strict_types=1);

namespace Grimoire\Repository;

/** Builds a "contains" search in which % and _ typed by the visitor are plain characters. Use with ESCAPE '!'. */
final class Like
{
    public static function contains(string $text): string
    {
        return '%' . strtr($text, ['!' => '!!', '%' => '!%', '_' => '!_']) . '%';
    }
}
