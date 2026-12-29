# -*- coding: utf-8 -*-
"""Coleta do poe.ninja com respostas salvas da API (29/12/2026, em fixtures/ninja) e as regras do ciclo que dependem dela. Nenhum teste usa a rede."""
import json, os, sys, tempfile, time, unittest
from unittest.mock import patch

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "kit"))
import audit, ninja_meta, report_issue  # noqa: E402

FIX = os.path.join(HERE, "fixtures", "ninja")
HASH = "9c2297fc2e87fe04ad3aeadb2b492b0508d3f77e76472b9361d7d261e9a8438a"


def fixture(name):
    with open(os.path.join(FIX, name), "rb") as f: return f.read()


def fake(**over):
    """Substitui a rede: cada endereço devolve a resposta salva, ou a que o teste passar."""
    calls = []

    def fetch(url):
        calls.append(url)
        key = "state" if url.endswith("/index-state") else "ladder" if url.endswith("/build-index-state") else "page"
        return over.get(key) or fixture({"state": "index-state.json", "ladder": "build-index-state.json", "page": "builds-page.html"}[key])
    fetch.calls = calls
    return fetch


class Collect(unittest.TestCase):
    def test_state_without_snapshot_versions_reads_the_builds_page(self):
        self.assertNotIn("snapshotVersions", json.loads(fixture("index-state.json")))
        fetch = fake()
        out = ninja_meta.collect(fetch=fetch, today="2026-12-29")
        self.assertEqual((out["league"], out["snapshot"], out["overview"], out["passiveTree"]), ("Conquerors of Wraeclast", HASH, "conquerors-of-wraeclast", "PassiveTree-1.0"))
        self.assertEqual((out["characters"], out["fetched"]), (248325, "2026-12-29"))
        self.assertEqual(out["ascendancies"]["Master at Arms"], {"n": 56571, "share": 22.78})
        self.assertIn("https://poe.ninja/poe2/builds/conquerorsofwraeclast", fetch.calls)
        self.assertFalse([u for u in fetch.calls if "protected" in u])

    def test_state_with_snapshot_versions_does_not_need_the_page(self):
        st = json.loads(fixture("index-state.json"))                              # formato anterior, montado sobre a resposta salva
        st["snapshotVersions"] = [{"url": "conquerorsofwraeclast", "name": "Conquerors of Wraeclast", "version": "v-antiga", "snapshotName": "conquerors-of-wraeclast", "passiveTree": "PassiveTree-1.0"}]
        fetch = fake(state=json.dumps(st).encode())
        self.assertEqual(ninja_meta.collect(fetch=fetch)["snapshot"], "v-antiga")
        self.assertFalse([u for u in fetch.calls if "/builds/" in u])

    def test_missing_data_is_a_clear_error(self):
        cases = {"sem liga": dict(state=b'{"economyLeagues": []}'), "página sem versão": dict(page=b"<html></html>"), "sem estatísticas": dict(ladder=b'{"leagueBuilds": []}')}
        for name, over in cases.items():
            with self.subTest(name), self.assertRaises(ninja_meta.CollectError):
                ninja_meta.collect(fetch=fake(**over))

    def test_failure_keeps_the_previous_snapshot(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "s.json")
            with open(p, "w") as f: f.write("anterior")
            with patch.object(ninja_meta, "OUT", p), patch.object(ninja_meta, "collect", side_effect=KeyError("snapshotVersions")), patch.object(sys, "argv", ["x"]):
                with self.assertRaises(SystemExit) as e: ninja_meta.main()
            self.assertTrue(e.exception.code)
            with open(p) as f: self.assertEqual(f.read(), "anterior")


class SnapshotAge(unittest.TestCase):
    def levels(self, days, detail=None):
        day = time.strftime("%Y-%m-%d", time.localtime(time.time() - days * 86400))
        with patch.object(audit, "issues", []) as got:
            audit.check_registry(dict(snapshot=dict(league="Atual", fetched=day), detail=detail, builds=[]))
            return {i["code"]: i["level"] for i in got if i["code"] != "orphan-folder"}

    def test_old_snapshot_fails_the_cycle(self):
        self.assertEqual(self.levels(20), {"snapshot-old": "E"})
        self.assertEqual(self.levels(13), {})

    def test_detail_from_another_league_is_a_warning(self):
        self.assertEqual(self.levels(1, dict(league="Anterior", fetched="2026-11-16")), {"detail-old": "W"})


class Issue(unittest.TestCase):
    def publish(self, labelled, everything):
        calls = []

        def run(*a):
            calls.append(a)
            return json.dumps(labelled if "--label" in a else everything) if a[:2] == ("issue", "list") else ""
        with tempfile.TemporaryDirectory() as d: report_issue.publish("texto", os.path.join(d, "b.md"), run)
        self.assertEqual(calls[0][:3], ("label", "create", "automacao"))          # a etiqueta existe antes de ser usada
        return calls[-1]

    def test_updates_the_labelled_issue(self):
        self.assertEqual(self.publish([{"number": 5, "title": "x"}], [])[:3], ("issue", "edit", "5"))

    def test_adopts_the_newest_unlabelled_issue(self):
        t = report_issue.TITLE
        last = self.publish([], [{"number": 16, "title": t}, {"number": 17, "title": t}, {"number": 99, "title": "outra"}])
        self.assertEqual(last[:5], ("issue", "edit", "17", "--add-label", "automacao"))

    def test_creates_only_when_there_is_none(self):
        last = self.publish([], [])
        self.assertEqual(last[:2], ("issue", "create")); self.assertIn("automacao", last)


if __name__ == "__main__":
    unittest.main()
