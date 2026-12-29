<?php

declare(strict_types=1);

namespace Grimoire\Controller;

use Doctrine\ORM\EntityManager;
use Grimoire\Entity\Dataset;
use Grimoire\Http\ApiException;
use Grimoire\Http\Json;
use Grimoire\Http\Query;
use Grimoire\Repository\Page;
use Laminas\Http\PhpEnvironment\Request;
use Laminas\Http\PhpEnvironment\Response;
use Laminas\Mvc\Controller\AbstractActionController;
use Laminas\Mvc\MvcEvent;
use Symfony\Contracts\Cache\ItemInterface;
use Symfony\Contracts\Cache\TagAwareCacheInterface;

/** What every endpoint shares: read-only check, cache, paging and the JSON envelope. */
abstract class ApiController extends AbstractActionController
{
    public const CACHE_TAG = 'api';

    private const CACHE_SECONDS = 3600;

    public function __construct(protected readonly EntityManager $entities, private readonly TagAwareCacheInterface $cache)
    {
    }

    public function onDispatch(MvcEvent $e): mixed
    {
        $request = $e->getRequest();
        assert($request instanceof Request);
        if (! $request->isGet() && ! $request->isHead()) {
            throw ApiException::methodNotAllowed();
        }

        return parent::onDispatch($e);
    }

    /**
     * Answers from the cache, or runs $body and keeps the result. The import clears everything under CACHE_TAG.
     *
     * @param callable(): array<string, mixed> $body
     */
    protected function answer(callable $body): Response
    {
        $request  = $this->getRequest();
        $response = $this->getResponse();
        assert($request instanceof Request && $response instanceof Response);

        $params = $request->getQuery()->toArray();
        ksort($params);
        $key = hash('xxh128', $request->getUri()->getPath() . '?' . http_build_query($params));
        $hit = true;

        $result = $this->cache->get($key, function (ItemInterface $item) use ($body, &$hit): array {
            $hit = false;
            $item->expiresAfter(self::CACHE_SECONDS)->tag(self::CACHE_TAG);

            return $body();
        });
        $response->getHeaders()->addHeaderLine('X-Cache', $hit ? 'HIT' : 'MISS');

        return Json::write($response, $result);
    }

    /**
     * @param list<string> $filters
     * @param array<string, string> $sorts
     * @param callable(Query, string, string, int, int): Page<object> $search
     * @return array<string, mixed>
     */
    protected function list(array $filters, array $sorts, callable $search): array
    {
        $request = $this->getRequest();
        assert($request instanceof Request);
        $query = new Query($request->getQuery()->toArray(), [...$filters, 'sort', 'order', 'page', 'per_page']);

        $page = $search(
            $query,
            $query->choice('sort', array_keys($sorts)) ?? array_key_first($sorts) ?? '',
            $query->choice('order', ['asc', 'desc']) ?? 'asc',
            $query->int('page', 1, 10_000) ?? 1,
            $query->int('per_page', 1, 100) ?? 20,
        );

        return [
            'data' => array_map(static fn (object $row): array => $row->toSummary(), $page->rows),
            'meta' => $page->meta() + $this->dataset(),
        ];
    }

    /**
     * @param class-string $entity
     * @param array<string, mixed> $where
     * @return array<string, mixed>
     */
    protected function one(string $entity, array $where, string $label): array
    {
        $this->refuseFilters();
        $row = $this->entities->getRepository($entity)->findOneBy($where)
            ?? throw ApiException::notFound(sprintf('%s "%s" was not found.', $label, reset($where)));

        return ['data' => $row->toArray(), 'meta' => $this->dataset()];
    }

    /** For the addresses that are not lists. */
    protected function refuseFilters(): void
    {
        $request = $this->getRequest();
        assert($request instanceof Request);
        new Query($request->getQuery()->toArray(), []);
    }

    /** @return array<string, string> */
    protected function dataset(): array
    {
        return $this->entities->getRepository(Dataset::class)->findOneBy([])?->toArray() ?? [];
    }
}
