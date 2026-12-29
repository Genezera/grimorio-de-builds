# Automação do Grimório

O que roda sozinho, o que decide por número e o que ainda precisa de uma pessoa — sem prometer o que não existe.

## O ciclo (toda segunda, ou sob demanda)

`.github/workflows/update.yml` → `tools/update_all.py`:

| Etapa | Script | O que faz | Automático? |
|---|---|---|---|
| Coleta | `ninja_meta.py` | Lê do poe.ninja a liga atual (detectada sozinha), a versão do snapshot, o total de personagens e a parcela das 10 ascendências mais usadas. Não traz skill, DPS nem EHP (veja abaixo) | Sim |
| Dados do jogo | `sync_game.py`, `craft/fetch_mods.py` | Gems, itens, uniques, árvore, número do patch, preços e tabelas de mods. Baixa e confere tudo antes de gravar | Sim |
| Comparação | `patch_diff.py` | O que mudou para cada guia desde o patch em que ele foi revisado → `docs/patch-changes.md` e o aviso da página | Sim |
| Classificação | `registry.py` | Classe, ascendência, estilo e **rankings**: mais fácil, mais difícil, dano, clear, boss, clear + boss, mais resistente, fora do meta | Sim |
| Exportação | `export_api.py` | Grava `api/data/*.json`, os arquivos que a API em PHP importa | Sim |
| Descoberta | `discover.py` | Lista combinações ascendência + skill **fora do meta**, fortes e **sem guia** aqui → `docs/candidates.md` | Sim |
| Reconstrução | `build_all.py` | Regera todas as páginas | Sim |
| Auditoria | `audit.py` | Procura o que está perdido, quebrado ou impossível de seguir → `docs/audit.md` | Sim |
| Testes | `unittest` | Suíte do repositório | Sim |
| Publicação | workflow | Faz commit **só se auditoria e testes passarem**; se não, a execução termina com erro | Sim |
| Relatório | `report_issue.py` | Atualiza a issue única da etiqueta `automacao` com etapas, auditoria e candidatas (cria a etiqueta e a issue se não existirem) | Sim |

Rodar à mão: `python tools/update_all.py` (`--no-fetch` usa o snapshot salvo; `--no-build` só dados e auditoria).

## Quando a coleta falha

- O snapshot anterior é mantido e a issue mostra a etapa que falhou e o erro.
- Com mais de **14 dias** sem coleta, a auditoria acusa o erro `snapshot-old`: nada é publicado, a issue é atualizada e a execução termina com erro.
- Os testes de `tools/tests/test_ninja_meta.py` usam respostas salvas do poe.ninja (`tools/tests/fixtures/ninja`), incluindo a resposta sem `snapshotVersions`.

## De onde vêm DPS, EHP e uso por skill

Desde o 1.0, a busca de builds do poe.ninja fica num endereço protegido que recusa programas (403), e o coletor não tenta contornar isso. O último detalhe coletado (Forbidden Rites, 16/11/2026) está em `tools/dl/meta_detail.json`. Os rankings e as candidatas ainda usam esses números, sempre com a liga e a data ao lado, e a auditoria mantém o aviso `detail-old` enquanto a liga deles não for a atual.

## Como cada ranking é calculado

- **Fácil / difícil** — do próprio guia: skills ativas, passos de rotação, reservas de Spirit, supports, truques e uniques exigidos, relativos às builds do site. Silverfist e Oracle (que não usam o kit) têm nota editorial.
- **Dano** — percentil do DPS mediano dos personagens do topo daquela ascendência + skill, entre todas as combinações do poe.ninja. Número deles (PoB do poe.ninja), não meu.
- **Mais resistente** — mesmo método com o EHP.
- **Fora do meta** — parcela da skill dentro da ascendência: ≥ 25% meta, 5–25% alternativa, < 5% fora do meta.
- **Clear e boss** — hoje **notas editoriais** (1–5) em `IDENT` de `registry.py`; o boss mistura com o percentil de dano. O poe.ninja não expõe medida de clear, então isso não é automático ainda e a landing avisa.

## O que a auditoria verifica

Faixas de nível sem lacuna nem sobreposição, gems que entram depois do fim da fase, supports sem explicação, uniques definidos e nunca usados (ou usados sem definição), níveis inválidos, slots sem opção barata, Spirit acima do plausível, árvore desconectada do início da classe, fontes sem URL, páginas ausentes, `undefined`/`NaN` no texto visível, arquivos de `shared/` referenciados e inexistentes, pastas com `index.html` fora do registro, snapshot velho e builds em `revisar` (ninguém mais usa a skill principal).

- **Texto de árvore × corte** (`tree-text`): o texto "Árvore" de cada fase só pode citar notáveis que o corte dessa fase (ou seus Weapon Sets) realmente tem; falar de caminho ou de "próximo corte" é permitido.
- **Dano de árvore por fase** (`tree-damage`, `tools/deepcheck.py`): campanha (níveis 5–64) com 10+ nós e menos de 30 pontos somados de dano, velocidade e dano plano vira aviso. O número é medido na árvore, não no jogo.
- **Erro** reprova o ciclo. **Aviso** vai para o relatório. **Info** mostra o estado.
- Build com status `revisar` é a candidata a sair: o ciclo **avisa**, não apaga. Para aposentar, mude `status` para `aposentada` no registro — ela some da landing e das listas, e o histórico do Git guarda tudo.

## O que ainda NÃO é automático

1. **Escrever um guia novo.** O ciclo *acha* a candidata e mostra os números; montar as fases nível a nível, itens, árvore e rotação com sentido é trabalho de curadoria (fica na issue "Automação"). Publicar guia gerado sem revisão vai contra o objetivo "dá para seguir sem problema".
2. **"Divertida" e "fácil de seguir".** Não há número para isso; a facilidade calculada é uma proxy (menos botões e reservas). A escolha final é humana.
3. **DPS, EHP e uso por skill da liga atual.** Dependem de acesso autorizado pelo poe.ninja.
4. **Revisar um guia para o patch novo.** O ciclo lista o que mudou e mostra o aviso na página; ajustar gems, árvore e itens e testar no jogo é trabalho humano. Só depois disso mude o patch e a data do guia em `tools/reviews.json`.
5. **Verificar no jogo.** A auditoria confere coerência interna e dados; nenhum robô joga a build. Alguém precisa jogar o Ato 1 de vez em quando.
