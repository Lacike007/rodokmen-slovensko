#!/usr/bin/env python3
"""Virtuálne cintoríny (virtualnycintorin.sk) – vyhľadanie zosnulých a cintorínov bez prehliadača.

Web má vyše milióna zosnulých z obcí, ktoré sú zapojené (hlavne 20. a 21. storočie). Pri zosnulom uvádza dátum
úmrtia a vek, pri ženách aj rodné priezvisko, a kto leží v tom istom hrobe.

Nástroj volá LEN vyhľadávacie stránky `/hladajz` (zosnulí podľa mena) a `/hladaj` (cintoríny podľa obce alebo PSČ).
robots.txt webu (stav 29. 11. 2026) zakazuje robotom `/zosnuli/`, `/hrob/` a `/obec/` – tie nástroj nikdy nenačíta,
len vypíše odkazy, ktoré otvorí používateľ sám vo svojom prehliadači (automatizovaný prehliadač je tiež robot).

Použitie (z koreňa projektu, na Windows `python -I -X utf8`):
  cintorin.py hladaj "Priezvisko"                 -> cintoríny, kde je zosnulý s týmto priezviskom, a počty
  cintorin.py hladaj "J Novak" [--rodne]          -> s iniciálou krstného mena; --rodne = hľadať aj podľa rodného priezviska
  cintorin.py cintoriny "Obec alebo PSČ"          -> cintoríny v obci (počet hrobov a zosnulých)
Výsledok sa uloží aj do pracovni/cintorin/<dotaz>.md (aby sa ten istý dotaz nemusel opakovať).

Pravidlá webu pre vyhľadávanie: priezvisko musí byť celé (presná zhoda), diakritika sa ignoruje, namiesto krstného
mena stačí iniciála. Rok narodenia z veku je odhad ±1 rok; dátum veď ako „podľa Virtuálne cintoríny“ (stav prob),
kým ho nepotvrdí matrika alebo úmrtný list.

Šetrnosť: všetky požiadavky idú cez brzdu tools/slusne.py (spoločný limit pre všetky procesy). Jeden príkaz = jedna
požiadavka. Pri 429/503/403 sa web zastaví a nástroj skončí kódom 3 – neobchádzať.
"""
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); import slusne  # noqa: E402,F401 – brzda (tools/slusne.py)

import html, os, re, sys, unicodedata, urllib.error, urllib.parse, urllib.request
for _s in (sys.stdout, sys.stderr):   # UTF-8 výstup aj na Windows bez -X utf8
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

WEB = "https://www.virtualnycintorin.sk"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VYSTUP = os.path.join(ROOT, "pracovni", "cintorin")
UA = "Mozilla/5.0 (rodokmen; vyhladanie mena)"
POVOLENE = re.compile(r"^/hladajz?$")          # robots.txt: /zosnuli/, /hrob/, /obec/ robotom zakázané
RIADOK = re.compile(
    r'<tr>\s*<td><a href="(?P<odkaz>/(?:zosnuli|cintorin)/\d+[^"]*)"[^>]*>(?P<nazov>.*?)</a></td>'
    r'(?:\s*<td>(?P<psc>\d{5})</td>)?'
    r'\s*<td>(?:<a[^>]*>)?(?P<okres>.*?)(?:</a>)?</td>'
    r'\s*<td>(?P<hroby>\d+)</td>\s*<td>(?P<zosnuli>\d+)</td>'
    r'\s*<td class="poslzm">(?P<zmena>[^<]*)</td>', re.S)


def get(cesta, params):
    if not POVOLENE.match(cesta):
        sys.exit(f"{cesta}: robots.txt virtualnycintorin.sk túto časť robotom zakazuje – otvor ju sám v prehliadači.")
    url = f"{WEB}{cesta}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return url, r.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        sys.exit(f"virtualnycintorin.sk vrátil HTTP {e.code} pre {url}")


def text(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def nazov_suboru(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_") or "dotaz"


def vypis(nadpis, url, stranka, hlavicka_poctu, subor):
    riadky = [m.groupdict() for m in RIADOK.finditer(stranka)]
    out = [f"# {nadpis}", "", f"Dotaz: {url}", ""]
    if not riadky:
        out.append("Nič sa nenašlo (alebo obec nemá cintorín na virtualnycintorin.sk).")
    else:
        out += [f"| Obec – cintorín | Okres | Hroby | {hlavicka_poctu} | Zmena | Odkaz (otvor sám v prehliadači) |",
                "|---|---|---|---|---|---|"]
        for r in riadky:
            okres = text(r["okres"]) + (f" ({r['psc']})" if r.get("psc") else "")
            out.append(f"| {text(r['nazov'])} | {okres} | {r['hroby']} | {r['zosnuli']} | {r['zmena'].strip()} "
                       f"| {WEB}{html.unescape(r['odkaz'])} |")
        out += ["", "Zoznam zosnulých a detail hrobu otvor sám vo svojom prehliadači (robots.txt ich robotom zakazuje).",
                "Dátum úmrtia z webu veď ako „podľa Virtuálne cintoríny“ (prob), kým ho nepotvrdí matrika."]
    os.makedirs(VYSTUP, exist_ok=True)
    cesta = os.path.join(VYSTUP, subor + ".md")
    with open(cesta, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out))
    print(f"\nuložené: {os.path.relpath(cesta, ROOT)}")


def main():
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ("hladaj", "cintoriny"):
        sys.exit(__doc__)
    dotaz = a[1].strip()
    if not 3 <= len(dotaz) <= 40 or "/" in dotaz:
        sys.exit("Dotaz musí mať 3 až 40 znakov (web viac nepustí).")
    if a[0] == "hladaj":
        params = {"s": dotaz}
        if "--rodne" in a:
            params["r"] = "1"
        url, stranka = get("/hladajz", params)
        vypis(f"Zosnulí: {dotaz}" + (" (aj rodné priezvisko)" if "--rodne" in a else ""), url, stranka,
              "Nájdení", "zosnuli_" + nazov_suboru(dotaz) + ("_rodne" if "--rodne" in a else ""))
    else:
        url, stranka = get("/hladaj", {"s": dotaz})
        vypis(f"Cintoríny: {dotaz}", url, stranka, "Zosnulí", "cintoriny_" + nazov_suboru(dotaz))


if __name__ == "__main__":
    main()
