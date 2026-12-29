<?php

declare(strict_types=1);

namespace Grimoire;

use Grimoire\Http\ApiException;
use Grimoire\Http\Json;
use Laminas\Http\PhpEnvironment\Response;
use Laminas\Mvc\Application;
use Laminas\Mvc\MvcEvent;

final class Module
{
    /** @return array<string, mixed> */
    public function getConfig(): array
    {
        return require __DIR__ . '/../config/module.config.php';
    }

    public function onBootstrap(MvcEvent $event): void
    {
        // Runs before the framework's own HTML error pages: every error leaves the API as JSON.
        $event->getApplication()->getEventManager()->attach(MvcEvent::EVENT_DISPATCH_ERROR, $this->errorAsJson(...), 100);
    }

    public function errorAsJson(MvcEvent $event): Response
    {
        $error = $event->getParam('exception');

        if ($error instanceof ApiException) {
            [$status, $message] = [$error->status, $error->getMessage()];
        } elseif ($event->getError() === Application::ERROR_ROUTER_NO_MATCH) {
            [$status, $message] = [404, 'This address does not exist. See /api for the available endpoints.'];
        } else {
            // The visitor gets a neutral message; the detail goes to the server log only.
            error_log((string) ($error ?? $event->getError()));
            [$status, $message] = [500, 'Something went wrong on the server.'];
        }

        $response = $event->getResponse();
        assert($response instanceof Response);
        Json::write($response, ['error' => ['status' => $status, 'message' => $message]], $status);
        if ($status === 405) {
            $response->getHeaders()->addHeaderLine('Allow', 'GET, HEAD');
        }

        $event->stopPropagation();
        $event->setResult($response);

        return $response;
    }
}
