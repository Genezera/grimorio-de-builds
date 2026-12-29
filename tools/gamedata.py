# -*- coding: utf-8 -*-
"""Resumo comparável dos dados do Path of Building de um patch: gems (com os números nos níveis 1 e 20), uniques, bases e bases renomeadas.

sync_game.py grava o resumo em patches/<série>.json; patch_diff.py compara dois deles. O "antes" (0.5) foi gerado do Path of Building v0.24.0, a última versão com os dados do 0.5.5.
Uso: python gamedata.py <pasta com os .lua> <série>"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
NUM = r"-?\d+(?:\.\d+)?"


def _read(p):
    with open(p, encoding="utf-8") as f: return f.read()


def _num(x):
    v = round(float(x), 4)
    return int(v) if v == int(v) else v


def _skill_numbers(body, lv):
    """{nome do stat: valor} no nível pedido ({} se o gem não tem esse nível): linha de nível, stats constantes e stats por nível de cada parte da skill."""
    out = {}
    line = lambda txt: re.search(r"\[%d\] = \{ ([^\n]*)\}," % lv, txt)
    head, _, sets = body.partition("\n\tstatSets = {")
    lvl = line(head[head.find("\n\tlevels = {"):])
    if not lvl: return {}
    for k, v in re.findall(r"(\w+) = (%s)" % NUM, lvl.group(1)): out[k] = _num(v)
    for part in re.split(r"\n\t\t\[\d+\] = \{", sets)[1:]:
        label = (re.search(r'label = "([^"]*)"', part) or [0, ""])[1]
        const = re.search(r"\n\t\t\tconstantStats = \{(.*?)\n\t\t\t\},", part, re.S)
        for k, v in re.findall(r'\{ "([^"]+)", (%s) \}' % NUM, const.group(1) if const else ""): out[f"{label}: {k}"] = _num(v)
        names = re.search(r"\n\t\t\tstats = \{(.*?)\n\t\t\t\},", part, re.S)
        vals = line(part[part.find("\n\t\t\tlevels = {"):])
        if names and vals:
            nums = re.findall(r"(?:^|, )(%s)(?=,)" % NUM, re.sub(r"\w+ = (\{[^}]*\}|%s)" % NUM, "", vals.group(1)))
            for k, v in zip(re.findall(r'"([^"]+)"', names.group(1)), nums): out[f"{label}: {k}"] = _num(v)
    return out


def gems(folder):
    skills = {}
    for f in glob.glob(os.path.join(folder, "skills_*.lua")):
        for m in re.finditer(r'skills\["([^"]+)"\] = \{(.*?)\n\}', _read(f), re.S): skills[m.group(1)] = m.group(2)
    out = {}
    for m in re.finditer(r'\["(Metadata/Items/Gems?/[^"]+)"\] = \{(.*?)\n\t\},', _read(os.path.join(folder, "Gems.lua")), re.S):
        s = lambda k: (re.search(k + r' = "([^"]*)"', m.group(2)) or [None, ""])[1]
        name, tier = s("name"), int((re.search(r"Tier = (\d+)", m.group(2)) or [0, 0])[1])
        if not name or (name in out and not tier): continue                      # cópia interna de skill de unique (Tier 0) não substitui o gem de verdade
        body = skills.get(s("grantedEffectId"), "")
        out[name] = dict(tier=tier, support="Support" in s("gemType") or "SupportGem" in m.group(1) or "SupportGem" in s("gameId"),
                         desc=(re.search(r'\n\tdescription = "((?:[^"\\]|\\.)*)"', body) or [0, ""])[1].replace('\\"', '"').replace("\\n", " "), lv1=_skill_numbers(body, 1), lv20=_skill_numbers(body, 20))
    return out


def bases(folder):
    """{nome da base: nível exigido}. Até a 0.5 a chave do arquivo era o próprio nome; na 1.0 é o id, e o nome vem dentro."""
    out = {}
    for f in glob.glob(os.path.join(folder, "pob_*.lua")):
        for m in re.finditer(r'itemBases\["([^"]+)"\] = \{(.*?)\n\}', _read(f), re.S):
            name = re.search(r'\n\tname = "([^"]+)"', m.group(2)); lv = re.search(r"req = \{[^}]*level = (\d+)", m.group(2))
            out[name.group(1) if name else m.group(1)] = int(lv.group(1)) if lv else 1
    return out


def uniques(folder, base_levels):
    """{nome: {base, level, mods}} só com a versão atual de cada unique (o arquivo guarda também as versões antigas, marcadas com {version:n})."""
    out = {}
    for f in glob.glob(os.path.join(folder, "pobu_*.lua")):
        for block in re.findall(r"\[\[(.*?)\]\]", _read(f), re.S):
            lines = [l.strip() for l in block.strip().splitlines() if l.strip()]
            if len(lines) < 2: continue
            keep = {}                                                            # índices que valem hoje; o arquivo antigo marcava versões velhas como "Variant: Pre x"
            for tag in ("version", "variant"):
                names = [l.split(":", 1)[1].strip() for l in lines if l.lower().startswith(tag + ":")]
                keep[tag] = {str(i) for i, n in enumerate(names, 1) if not re.match(r"Pre \d", n)}
            live = []
            for l in lines:
                marks = re.findall(r"\{(version|variant):([\d,]+)\}", l)
                if all(keep[t] & set(ids.split(",")) for t, ids in marks): live.append(re.sub(r"\{[a-z]+:[^}]*\}", "", l))
            rows = [l for l in live[1:] if not re.match(r"(Version|Variant|Source|League|Implicits|Selected|Has Alt|LevelReq|Requires Level|Limited to|Radius|Unreleased|Upgrade)\b.*:", l) and not l.startswith("Requires Level")]
            if not rows: continue
            lv = next((int(re.search(r"\d+", l).group()) for l in live if re.match(r"(LevelReq|Requires Level)", l)), None)
            out.setdefault(live[0], dict(base=rows[0], level=lv or base_levels.get(rows[0]), src="unique" if lv else "base", mods=rows[1:]))
    return out


def renamed(folder):
    p = os.path.join(folder, "RenamedBases.lua")
    return dict(re.findall(r'^\t\["([^"]+)"\] = "([^"]+)"', _read(p), re.M)) if os.path.exists(p) else {}


def summary(folder):
    b = bases(folder)
    return dict(gems=gems(folder), uniques=uniques(folder, b), bases=b, renamed=renamed(folder))


def save(folder, series):
    os.makedirs(os.path.join(HERE, "patches"), exist_ok=True)
    d = summary(folder)
    with open(os.path.join(HERE, "patches", series + ".json"), "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(d, ensure_ascii=False, sort_keys=True, separators=(",", ":")).replace('"},"', '"},\n"') + "\n")
    return d


if __name__ == "__main__":
    print({k: len(v) for k, v in save(sys.argv[1], sys.argv[2]).items()})
