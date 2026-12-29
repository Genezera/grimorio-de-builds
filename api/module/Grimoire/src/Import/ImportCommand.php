<?php

declare(strict_types=1);

namespace Grimoire\Import;

use Symfony\Component\Console\Command\Command;
use Symfony\Component\Console\Input\InputInterface;
use Symfony\Component\Console\Output\OutputInterface;

final class ImportCommand extends Command
{
    public function __construct(private readonly Importer $importer, private readonly string $directory)
    {
        parent::__construct('grimoire:import');
        $this->setDescription('Replaces the database content with the files in api/data.');
    }

    protected function execute(InputInterface $input, OutputInterface $output): int
    {
        $count = $this->importer->import($this->directory);
        $output->writeln(sprintf('Imported %d builds, %d items and %d passives.', $count['builds'], $count['items'], $count['passives']));

        return Command::SUCCESS;
    }
}
