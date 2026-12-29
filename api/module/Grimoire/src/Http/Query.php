<?php

declare(strict_types=1);

namespace Grimoire\Http;

/** Reads and checks the query string. A wrong or unknown filter is an error, never silently ignored. */
final class Query
{
    /**
     * @param array<array-key, mixed> $values
     * @param list<string> $allowed
     */
    public function __construct(private readonly array $values, array $allowed)
    {
        $unknown = array_diff(array_map(strval(...), array_keys($values)), $allowed);
        if ($unknown !== []) {
            throw ApiException::badRequest(sprintf('Unknown filter "%s". Available: %s.', reset($unknown), implode(', ', $allowed) ?: 'none'));
        }
    }

    public function text(string $name): ?string
    {
        $value = $this->values[$name] ?? null;
        if ($value === null) {
            return null;
        }
        if (! is_string($value) || trim($value) === '' || mb_strlen($value) > 80 || ! mb_check_encoding($value, 'UTF-8')) {
            throw ApiException::badRequest(sprintf('"%s" must be a text of 1 to 80 characters.', $name));
        }

        return trim($value);
    }

    /** @param list<string> $options */
    public function choice(string $name, array $options): ?string
    {
        $value = $this->text($name);
        if ($value !== null && ! in_array($value, $options, true)) {
            throw ApiException::badRequest(sprintf('"%s" must be one of: %s.', $name, implode(', ', $options)));
        }

        return $value;
    }

    public function int(string $name, int $min, int $max): ?int
    {
        $value = $this->text($name);
        if ($value === null) {
            return null;
        }
        $number = filter_var($value, FILTER_VALIDATE_INT, ['options' => ['min_range' => $min, 'max_range' => $max]]);
        if ($number === false) {
            throw ApiException::badRequest(sprintf('"%s" must be a whole number from %d to %d.', $name, $min, $max));
        }

        return $number;
    }

    public function bool(string $name): ?bool
    {
        $value = $this->choice($name, ['true', 'false']);

        return $value === null ? null : $value === 'true';
    }
}
