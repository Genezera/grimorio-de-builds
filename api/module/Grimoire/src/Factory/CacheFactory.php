<?php

declare(strict_types=1);

namespace Grimoire\Factory;

use Laminas\ServiceManager\Factory\FactoryInterface;
use Psr\Container\ContainerInterface;
use Symfony\Component\Cache\Adapter\ArrayAdapter;
use Symfony\Component\Cache\Adapter\RedisAdapter;
use Symfony\Component\Cache\Adapter\TagAwareAdapter;
use Symfony\Contracts\Cache\TagAwareCacheInterface;

/** Redis when REDIS_URL is set; otherwise a cache that lasts one request. If Redis stops, the API still answers, only slower. */
final class CacheFactory implements FactoryInterface
{
    public function __invoke(ContainerInterface $container, $requestedName, ?array $options = null): TagAwareCacheInterface
    {
        $url = $container->get('config')['grimoire']['redis_url'];

        return new TagAwareAdapter($url === null
            ? new ArrayAdapter()
            : new RedisAdapter(RedisAdapter::createConnection($url, ['lazy' => true, 'timeout' => 1]), 'grimoire'));
    }
}
