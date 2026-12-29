#!/bin/sh
# Prepares the database, then hands over to PHP-FPM. Safe to run on every start.
set -e
php bin/console migrations:migrate --no-interaction --allow-no-migration
php bin/console grimoire:import
exec php-fpm
