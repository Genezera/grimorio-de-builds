FROM php:8.4-fpm-alpine AS base
RUN apk add --no-cache --virtual .build $PHPIZE_DEPS \
    && pecl install redis && docker-php-ext-enable redis \
    && docker-php-ext-install pdo_mysql opcache \
    && apk del .build
RUN mv "$PHP_INI_DIR/php.ini-production" "$PHP_INI_DIR/php.ini" \
    && echo 'expose_php = Off' > "$PHP_INI_DIR/conf.d/grimoire.ini"
COPY --from=composer:2 /usr/bin/composer /usr/bin/composer
WORKDIR /app
# The packages are installed before the code is copied: changing the code does not download them again.
COPY composer.json composer.lock ./

FROM base AS test
RUN composer install --no-interaction --no-progress --no-autoloader
COPY . .
RUN composer dump-autoload
CMD ["sh", "-c", "vendor/bin/phpunit && vendor/bin/phpstan analyse --no-progress --memory-limit=512M"]

FROM base AS app
RUN composer install --no-dev --no-interaction --no-progress --no-autoloader
COPY . .
RUN composer dump-autoload --no-dev --classmap-authoritative
CMD ["sh", "docker/start.sh"]
