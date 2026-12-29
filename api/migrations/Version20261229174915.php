<?php

declare(strict_types=1);

namespace Grimoire\Migration;

use Doctrine\DBAL\Schema\Schema;
use Doctrine\Migrations\AbstractMigration;

/** First version of the database: builds, items, passive tree and the links between them. */
final class Version20261229174915 extends AbstractMigration
{
    public function getDescription(): string
    {
        return 'Create builds, items, passives and their join tables';
    }

    public function up(Schema $schema): void
    {
        $this->addSql('CREATE TABLE build (id INT AUTO_INCREMENT NOT NULL, slug VARCHAR(60) NOT NULL, title VARCHAR(120) NOT NULL, character_class VARCHAR(40) NOT NULL, ascendancy VARCHAR(40) NOT NULL, tags JSON NOT NULL, ease_rating INT NOT NULL, clear_rating INT NOT NULL, boss_rating INT NOT NULL, reviewed_patch VARCHAR(20) NOT NULL, reviewed_league VARCHAR(80) NOT NULL, reviewed_on DATE NOT NULL, outdated TINYINT NOT NULL, removed_items JSON NOT NULL, removed_passives JSON NOT NULL, UNIQUE INDEX UNIQ_BDA0F2DB989D9B62 (slug), PRIMARY KEY (id)) DEFAULT CHARACTER SET utf8mb4');
        $this->addSql('CREATE TABLE build_item (build_id INT NOT NULL, item_id INT NOT NULL, INDEX IDX_186748F417C13F8B (build_id), INDEX IDX_186748F4126F525E (item_id), PRIMARY KEY (build_id, item_id)) DEFAULT CHARACTER SET utf8mb4');
        $this->addSql('CREATE TABLE build_passive (build_id INT NOT NULL, passive_id INT NOT NULL, INDEX IDX_5B7A804317C13F8B (build_id), INDEX IDX_5B7A80436D157422 (passive_id), PRIMARY KEY (build_id, passive_id)) DEFAULT CHARACTER SET utf8mb4');
        $this->addSql('CREATE TABLE dataset (id INT NOT NULL, league VARCHAR(80) NOT NULL, patch VARCHAR(20) NOT NULL, game_data_on DATE NOT NULL, prices_on DATE NOT NULL, PRIMARY KEY (id)) DEFAULT CHARACTER SET utf8mb4');
        $this->addSql('CREATE TABLE item (id INT AUTO_INCREMENT NOT NULL, slug VARCHAR(120) NOT NULL, name VARCHAR(120) NOT NULL, kind VARCHAR(10) NOT NULL, item_class VARCHAR(40) DEFAULT NULL, base_name VARCHAR(120) DEFAULT NULL, level INT NOT NULL, mods JSON NOT NULL, price_amount DOUBLE PRECISION DEFAULT NULL, price_currency VARCHAR(20) DEFAULT NULL, price_listings INT DEFAULT NULL, UNIQUE INDEX UNIQ_1F1B251E989D9B62 (slug), INDEX item_filters (kind, item_class, level), PRIMARY KEY (id)) DEFAULT CHARACTER SET utf8mb4');
        $this->addSql('CREATE TABLE passive (stats_text LONGTEXT NOT NULL, id INT NOT NULL, name VARCHAR(120) NOT NULL, type VARCHAR(20) NOT NULL, ascendancy VARCHAR(40) DEFAULT NULL, stats JSON NOT NULL, INDEX passive_filters (type, ascendancy), PRIMARY KEY (id)) DEFAULT CHARACTER SET utf8mb4');
        $this->addSql('CREATE TABLE passive_connection (from_id INT NOT NULL, to_id INT NOT NULL, INDEX IDX_12EF8AAC78CED90B (from_id), INDEX IDX_12EF8AAC30354A65 (to_id), PRIMARY KEY (from_id, to_id)) DEFAULT CHARACTER SET utf8mb4');
        $this->addSql('ALTER TABLE build_item ADD CONSTRAINT FK_186748F417C13F8B FOREIGN KEY (build_id) REFERENCES build (id) ON DELETE CASCADE');
        $this->addSql('ALTER TABLE build_item ADD CONSTRAINT FK_186748F4126F525E FOREIGN KEY (item_id) REFERENCES item (id) ON DELETE CASCADE');
        $this->addSql('ALTER TABLE build_passive ADD CONSTRAINT FK_5B7A804317C13F8B FOREIGN KEY (build_id) REFERENCES build (id) ON DELETE CASCADE');
        $this->addSql('ALTER TABLE build_passive ADD CONSTRAINT FK_5B7A80436D157422 FOREIGN KEY (passive_id) REFERENCES passive (id) ON DELETE CASCADE');
        $this->addSql('ALTER TABLE passive_connection ADD CONSTRAINT FK_12EF8AAC78CED90B FOREIGN KEY (from_id) REFERENCES passive (id) ON DELETE CASCADE');
        $this->addSql('ALTER TABLE passive_connection ADD CONSTRAINT FK_12EF8AAC30354A65 FOREIGN KEY (to_id) REFERENCES passive (id) ON DELETE CASCADE');
    }

    public function down(Schema $schema): void
    {
        $this->addSql('ALTER TABLE build_item DROP FOREIGN KEY FK_186748F417C13F8B');
        $this->addSql('ALTER TABLE build_item DROP FOREIGN KEY FK_186748F4126F525E');
        $this->addSql('ALTER TABLE build_passive DROP FOREIGN KEY FK_5B7A804317C13F8B');
        $this->addSql('ALTER TABLE build_passive DROP FOREIGN KEY FK_5B7A80436D157422');
        $this->addSql('ALTER TABLE passive_connection DROP FOREIGN KEY FK_12EF8AAC78CED90B');
        $this->addSql('ALTER TABLE passive_connection DROP FOREIGN KEY FK_12EF8AAC30354A65');
        $this->addSql('DROP TABLE build');
        $this->addSql('DROP TABLE build_item');
        $this->addSql('DROP TABLE build_passive');
        $this->addSql('DROP TABLE dataset');
        $this->addSql('DROP TABLE item');
        $this->addSql('DROP TABLE passive');
        $this->addSql('DROP TABLE passive_connection');
    }
}
