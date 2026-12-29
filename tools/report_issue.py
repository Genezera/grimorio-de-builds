# -*- coding: utf-8 -*-
"""Mantém UMA issue aberta com o relatório do ciclo automático (etiqueta "automacao"): atualiza a que existe e só cria quando não há nenhuma.

A etiqueta é criada antes, porque `gh issue create --label` falha quando ela não existe (era assim que nascia uma issue nova, sem etiqueta, a cada semana).
Uso (no workflow): PASSED=success|failure python tools/report_issue.py     (--dry-run só imprime o relatório)"""
import json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.join(HERE, "..")
LABEL, TITLE = "automacao", "Automação: candidatas e auditoria"


def gh(*args):
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True, encoding="utf-8").stdout


def read(path, default=""):
    p = os.path.join(REPO, *path.split("/"))
    return open(p, encoding="utf-8").read() if os.path.exists(p) else default


def body(passed):
    cycle = json.loads(read("tools/dl/last_update.json", "{}"))
    today = time.strftime("%Y-%m-%d")
    steps = cycle.get("steps", []) if (cycle.get("date") or "").startswith(today) else []
    out = [f"Ciclo automático de {today}: **{'aprovado e publicado' if passed == 'success' else 'REPROVADO, nada foi publicado'}**", "", "### Etapas", ""]
    out += [f"- {'ok' if s['ok'] else '**FALHOU**'} — {s['step']}" + ("" if s["ok"] else "".join(f"\n  - `{t}`" for t in s.get("tail", []))) for s in steps] or ["O ciclo não chegou ao fim: veja o log da execução."]
    out += ["", "### Auditoria", "", *read("docs/audit.md").splitlines()[2:40], "", "### Candidatas a novas builds", "", *read("docs/candidates.md").splitlines()[2:24]]
    return "\n".join(out) + "\n"


def find(run=gh):
    """Número da issue aberta do ciclo: pela etiqueta; sem ela, a mais nova com o mesmo título (as antigas nasceram sem etiqueta)."""
    ask = lambda *a: json.loads(run("issue", "list", "--state", "open", "--limit", "200", "--json", "number,title", *a) or "[]")
    rows = ask("--label", LABEL) or [r for r in ask() if r["title"] == TITLE]
    return max((r["number"] for r in rows), default=None)


def publish(text, path, run=gh):
    with open(path, "w", encoding="utf-8") as f: f.write(text)
    run("label", "create", LABEL, "--force", "--description", "Relatório do ciclo automático", "--color", "C9A227")
    n = find(run)
    if n: run("issue", "edit", str(n), "--add-label", LABEL, "--body-file", path)
    else: run("issue", "create", "--title", TITLE, "--label", LABEL, "--body-file", path)
    return n


if __name__ == "__main__":
    text = body(os.environ.get("PASSED", "failure"))
    if "--dry-run" in sys.argv: print(text)
    else:
        n = publish(text, os.path.join(os.environ.get("RUNNER_TEMP", HERE), "issue-body.md"))
        print(f"issue #{n} atualizada" if n else "issue criada")
