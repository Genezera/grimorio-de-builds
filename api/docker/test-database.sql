-- The tests erase their database, so they get one of their own.
CREATE DATABASE grimoire_test CHARACTER SET utf8mb4;
GRANT ALL ON grimoire_test.* TO 'grimoire'@'%';
