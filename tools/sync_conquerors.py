# -*- coding: utf-8 -*-
"""Coleta os dados da liga Conquerors of Wraeclast no PoE2DB: tropas, construções das fortalezas e materiais de reforja.

  python tools/sync_conquerors.py             baixa a página, grava tools/dl/conquerors.json e a arte em shared/art/conquerors/
  python tools/sync_conquerors.py pagina.html usa uma cópia já salva da página
  python tools/sync_conquerors.py --prices    só atualiza os preços dos materiais (poe.ninja); roda no ciclo semanal

Só fatos do jogo (nomes, números e efeitos em inglês). O texto da página fica em tools/conquerors/ctext.py."""
import datetime, html, io, json, os, re, sys, time, urllib.request
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, "..", "shared", "art", "conquerors")
OUT = os.path.join(HERE, "dl", "conquerors.json")
PAGE = "https://poe2db.tw/us/Conquerors_of_Wraeclast"
LEAGUE = "Conquerors of Wraeclast"
PRICES = "https://poe.ninja/poe2/api/economy/exchange/current/overview?type=Forgemarks&league=" + LEAGUE.replace(" ", "%20")
CDN = "https://cdn.poe2db.tw/image/"
BANNERS = {"ban-general": ("KnightAscendancy", .3), "ban-commander": ("DuelistBaseIllustration", .22), "ban-forgemaster": ("SmithOfKitavaAscendancy", .3), "ban-reaper": ("BloodMageAscendancy", .25)}   # arte de classe, altura do corte
TAGS = ("Human", "Beast", "Undead", "Demon", "Gargantuan", "Lightweight", "Melee", "Ranged")
EXTRA = {"reward-boots": "Art/2DItems/Effects/shoes/LordswornBoots.webp", "reward-gloves": "Art/2DItems/Effects/gloves/LordswornGloves.webp",
         "reward-body": "Art/2DItems/Effects/BodyArmour/LordswornBodyArmour.webp", "reward-helmet": "Art/2DItems/Effects/Hats/LordswornHelmet.webp",
         "banner-ezomyte": "Art/2DArt/SkillIcons/passives/Knight/KnightBannerEzomyte.webp", "banner-karui": "Art/2DArt/SkillIcons/passives/Knight/KnightBannerKarui.webp",
         "banner-maraketh": "Art/2DArt/SkillIcons/passives/Knight/KnightBannerMaraketh.webp"}


def get(url):
    time.sleep(.3)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Referer": "https://poe2db.tw/"})
    return urllib.request.urlopen(req, timeout=30).read()


def text(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", html.unescape(name).lower()).strip("-")


def cards(page, title):
    """Cartões da seção `title /N` da página, na ordem em que aparecem."""
    parts = re.split(r'<h5[^>]*>', page)
    body = next(p for p in parts if text(p[:200]).startswith(title + " /")).split("Community Wiki")[0].split('<div class="tab-pane')[0]
    return body.split('<div class="col">')[1:]


def field(card, label):
    m = re.search(rf"{label}:\s*(?:</span>)?\s*(.*?)</div>", card, re.S)
    return text(m[1]) if m else ""


def number(s):
    m = re.search(r"\d+", s.replace(",", ""))
    return int(m[0]) if m else None


def troops(page):
    out = {}
    for c in cards(page, "Troops"):
        name = text(re.search(r'<div class="flex-grow-1 ms-2">(.*?)<div class="property">', c, re.S)[1])
        t = dict(name=name, faction=field(c, "Faction"), tags=[k for k in TAGS if f">{k} " in c or f"/>{k}" in c], power=number(field(c, "Power")), life=number(field(c, "Life")),
                 damage=number(field(c, "Damage")), atlas=number(field(c, "Atlas Cost")), bastion=number(field(c, "Bastion Cost")),
                 effects=[text(e) for e in re.findall(r'class="size32" ?/><div>(.*?)</div>', c, re.S)], art=(re.search(r"image/(Art/[^\"]*Portraits[^\"]*)", c) or [0, None])[1])
        old = out.get(name)
        if not old or (t["bastion"] and not old["bastion"]): out[name] = t                       # a mesma tropa aparece mais de uma vez: fica a que tem o custo na fortaleza
    return list(out.values())


def buildings(page):
    out = []
    for c in cards(page, "Buildings"):
        name = text(re.search(r'<div class="flex-grow-1 ms-2">(.*?)<div>', c, re.S)[1])
        rest = [text(d) for d in re.findall(r"<div>((?:(?!<div).)*?)</div>", c, re.S)]
        out.append(dict(name=name, faction=field(c, "Faction"), cost=number(field(c, "Cost")), troop=field(c, "Troop"), what=rest[-1]))
    return out


def materials(page):
    out = []
    for c in cards(page, "Conquerors of Wraeclast Item"):
        m = re.search(r"image/(Art/2DItems/[^\"]*)\"[^>]*height=\"16\" ?/>(.*?)</a>", c, re.S)
        if m and text(m[2]) not in [o["name"] for o in out]: out.append(dict(name=text(m[2]), art=m[1], text=text(c.split('class="separator"', 1)[-1].split(">", 1)[-1]), stats=text(c)))
    return out


def picture(src, name, size):
    """Baixa uma arte do jogo uma única vez, em webp pequeno."""
    file = os.path.join(ART, name + ".webp")
    if not os.path.exists(file):
        im = Image.open(io.BytesIO(get(CDN + src))).convert("RGBA"); im.thumbnail((size, size), Image.LANCZOS)
        im.save(file, "WEBP", quality=86, method=6)
    return name + ".webp"


def banner(name, art, top):
    """Faixa 1400×437 (mesma medida das outras páginas de liga) cortada da ilustração quadrada de uma classe."""
    file = os.path.join(ART, name + ".webp")
    if os.path.exists(file): return
    im = Image.open(io.BytesIO(get(CDN + f"Art/2DArt/BaseClassIllustrations/{art}.webp"))).convert("RGB")
    w, h = im.size; cut = round(w * 437 / 1400); y = round((h - cut) * top)
    im.crop((0, y, w, y + cut)).resize((1400, 437), Image.LANCZOS).save(file, "WEBP", quality=78, method=6)


def prices():
    """{material: preço em Divine} e quantos Exalted vale um Divine."""
    d = json.loads(get(PRICES))
    names = {i["id"]: i["name"] for i in d["items"]}
    if not d["lines"] or d["core"]["primary"] != "divine": raise ValueError("sem preços dos materiais")
    return dict(league=LEAGUE, date=datetime.date.today().isoformat(), exalted=d["core"]["rates"]["exalted"], divine={names[l["id"]]: l["primaryValue"] for l in d["lines"]})


def save(data):
    with open(OUT, "w", encoding="utf-8", newline="\n") as f: json.dump(data, f, ensure_ascii=False, indent=1)


def main(argv):
    if "--prices" in argv:
        data = json.load(open(OUT, encoding="utf-8")); data["prices"] = prices(); save(data)
        return print(len(data["prices"]["divine"]), "preços ·", data["prices"]["date"])
    page = open(argv[0], encoding="utf-8").read() if argv else get(PAGE).decode("utf-8")
    data = dict(source=PAGE, fetched=datetime.date.today().isoformat(), prices=prices(), troops=troops(page), buildings=buildings(page), materials=materials(page))
    per = {f: sum(b["faction"] == f for b in data["buildings"]) for f in ("Karui", "Ezomyte", "Maraketh")}
    assert set(per.values()) == {23}, f"a página mudou: construções por facção = {per}"            # o desafio The Commander pede 23 por facção
    assert len(data["troops"]) > 60 and all(t["power"] and t["life"] for t in data["troops"]), "a página mudou: tropas incompletas"
    os.makedirs(ART, exist_ok=True)
    for t in data["troops"]: t["art"] = picture(t["art"], "t-" + slug(t["name"]), 96) if t["art"] else None
    for m in data["materials"]: m["art"] = picture(m["art"], "m-" + slug(m["name"]), 96)
    for name, src in EXTRA.items(): picture(src, name, 220)
    for name, (art, top) in BANNERS.items(): banner(name, art, top)
    save(data)
    print(len(data["troops"]), "tropas ·", len(data["buildings"]), "construções ·", len(data["materials"]), "itens")


if __name__ == "__main__": main(sys.argv[1:])
