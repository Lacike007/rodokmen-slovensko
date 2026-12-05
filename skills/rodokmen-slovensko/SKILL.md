---
name: rodokmen-slovensko
description: Slovenský doplnok k skillu rodokmen – matriky na Slovensku a v bývalom Uhorsku (FamilySearch, maďarské a latinské zápisy), žiadosti na matričné úrady vo Worde, rodinné dokumenty (PDF skeny), domovské právo, hroby. Použi spolu so skillom rodokmen vždy, keď ide o slovenské/uhorské predky, žiadosť na matriku alebo triedenie rodinných dokumentov.
---

# Rodokmeň – slovenský doplnok

Dopĺňa skill **rodokmen** (ten je pre české archívy). Všetko z neho platí; tu sú len veci navyše pre Slovensko.
Komunikuj **po slovensky**.

## 1. Kde sú slovenské matriky
- **FamilySearch** – zbierka „Slovakia, Church and Synagogue Books, 1592–1935“ (cc=1554443). Väčšina kníh
  je online **len do ~1895–1905**, index (vyhľadávanie mien) je neúplný a končí zväčša okolo 1895.
  Používateľ sa prihlasuje sám (heslo nikdy nezadávaj).
- Mladšie záznamy: **štátne matriky od 1. 10. 1895** sú na matričných úradoch. Knihy idú do štátneho archívu
  až **100 rokov od posledného zápisu** (zákon 154/1994 § 5 ods. 3).
- Hľadaj vo farnosti, nie v obci: obec býva filiálka susednej farnosti. Farnosť zistíš z FS katalógu
  alebo zo schematizmu diecézy. Gréckokatolíci a rímskokatolíci majú oddelené knihy.
- Druhopisy (duplikáty) majú na FS často celé roky po sebe: krsty → sobáše → úmrtia, rok ≈ 6–8 snímok,
  sobáše bývajú 1 strana na rok.

## 2. Vyhľadávanie v indexe FamilySearch bez klikania
V otvorenej (prihlásenej) karte FamilySearch spusti cez `javascript_tool` kód z `reference/fs_index.js`.
Vráti riadky „meno | udalosti | rodičia | id“. Výstup nástroja sa reže (~2,5 kB) – výsledok ulož do
`window.out` a filtruj (napr. podľa farnosti). Detail záznamu cez API vracia 401 – otvor stránku
`https://www.familysearch.org/ark:/61903/1:1:<id>` a prečítaj ju (`get_page_text`).

## 3. Prehliadač snímok FamilySearch (praktické)
- Keď Claude in Chrome nefunguje (skúsenosť: vo Vivaldi karty vypadávali zo skupiny aj po reštarte), použi vlastné okno `scripts/fs_okno.py` (v priečinku tohto skillu) (Playwright Chromium, profil `~/.local/share/rodokmen-fs-profil`, náhodný lokálny port; **po práci vždy `stop`** – kým okno beží, mohol by sa k nemu pripojiť iný program na počítači): `PY=~/.local/share/rodokmen-pdf/bin/python; $PY <SKILL_DIR>/scripts/fs_okno.py start` → používateľ sa prihlási sám (Apple passkey cez QR/iPhone), potom `text <url>`, `js @subor.js`, `snimok <ark> out.jpg`, `obrazok out.png`. Index API: `fetch('/service/search/hr/v2/personas?…', {credentials:'include', headers:{accept:'application/json'}})`.
- Číslo snímky zadaj do poľa „Obrázok“ (triple-click, napíš číslo, Enter). V URL je `i` = číslo − 1.
- Približovanie: koliesko myši nad miestom (scroll up = zoom in). Pred `zoom` výrezom **odsuň kurzor** – inak zakryje text.
- Občas zamrzne snímanie obrazovky (CDP timeout) – počkaj 3 s a skús znova.
- Ak sa „stratí“ skupina kariet hneď po otvorení FS, zavolaj `tabs_context_mcp` s `createIfEmpty` a skús znova;
  pri opakovaní reštart `claude --chrome --continue`.

### Doplnky z forku xsigik/rodokmen-skill (overené v praxi inými, MIT)
- **Limit:** po ~1000 rýchlych požiadavkách FamilySearch vráti HTTP 429 a blokuje desiatky minút – len konkrétne snímky, nanajvýš pár za sekundu, žiadne hromadné listovanie.
- **Zoznam snímok filmu (DGS) bez klikania:** `fetch('/search/filmdatainfo/image-data', {method:'POST', credentials:'include', headers:{'content-type':'application/json'}, body: JSON.stringify({type:'film-data', args:{dgsNum:'00…', state:{i:'0'}, locale:'sk'}})})` → `images[]` = ARK snímok. Film otvoríš aj adresou `https://www.familysearch.org/search/film/<DGS doplnené nulami na 9 číslic>`.
- **Index:** hľadaj aj cez rodičov bez krstného mena (`q.fatherGivenName`, `q.motherSurname`), pri sobášoch `q.spouseSurname`, `q.marriageLikePlace`; index krstov uvádza len faru, obec a dom sú až na snímke. Výsledky stránky čítaj lacno z riadkov tabuľky: `[...document.querySelectorAll('tr')].map(r => [r.innerText.replace(/\s+/g,' ').trim(), r.querySelector('a[href*="1:1:"]')?.href]).filter(r => r[1])`.
- **Katalóg:** názov záznamu preceňuje („Cirkevná matrika 1762–1927“ má krsty, sobáše, úmrtia často len do 1895, ďalej len birmovky) – vždy prečítaj tabuľku filmov (poznámka | film | DGS).
- **Prehliadač snímok:** zavri spodný panel a daj „prispôsobiť“, inak vidíš len hornú časť dvojstrany. Stiahnutie cez ikonu → „Iba JPG“ (predvolené je PDF), súbor hneď premenuj na `<DGS>_<snímka>.jpg`.
- **Pozor:** podľa xsigik automatizovaný prehliadač bez prihláseného profilu dostáva „Access Denied – Error 15“; naše okno `fs_okno.py` má vlastný trvalý profil s prihlásením používateľa a funguje – keby začalo hlásiť Error 15, nepokúšaj sa to obísť.
- **Hroby a 20. storočie:** Košice – gisplan.kosice.sk, cintoriny.sk (časť obcí). Rusíni vedení po 1950 ako pravoslávni majú staršie zápisy v gréckokatolíckych knihách.

## 4. Maďarské a latinské výrazy v zápisoch
Pozri `reference/slovnik.md` (stav, náboženstvo, povolania, legitimita, uhorské názvy obcí).

## 5. Žiadosti na matričné úrady (zákon 154/1994 Z. z.)
- **§ 18 ods. 2**: výpis dostane osoba a **člen rodiny** – manžel, rodičia, deti, vnuci, pravnuci,
  prapravnuci, **súrodenci a ich deti**. Príbuzenstvo dolož rodnými listami (vnuk: svoj + rodiča).
- **§ 18 ods. 5**: **doslovný výpis sa vydáva len úradom** – nežiadaj ho. Žiadaj rodný / sobášny / úmrtný list
  a popros o ďalšie údaje zo zápisu, prípadne **nahliadnutie do matriky** (osobne, v prítomnosti matrikára).
- Výpis z elektronickej matriky vydá ktorýkoľvek matričný úrad; staré zápisy však bývajú len na úrade podľa miesta udalosti.
- Písomná žiadosť: matrika môže chcieť úradne overený podpis alebo podanie cez slovensko.sk. Odporuč najprv zavolať.
- **Údaje žiadateľa** sú v `data/ziadatel.md` – doplň ich automaticky. Žiadosť vytvor ako .docx:
  `python3 -I .claude/skills/rodokmen-slovensko/scripts/ziadost_docx.py <spec.json> dokumenty/ziadosti/<názov>.docx`
  (formát spec.json je v hlavičke skriptu; treba `python-docx`, napr. vo venv v scratchpade).
- Každá žiadosť má vlastný priečinok `dokumenty/ziadosti/<n>_<úrad>_<čo>/`: žiadosť, kópie príloh (`priloha_1_…pdf`) a `CO_POSLAT.txt` (komu, čo sa spýtať telefonicky, zaškrtávací zoznam).
- **Praktické skúsenosti** (čo matriky a archívy skutočne odpovedali, poplatky, lehoty): `reference/ziadosti_skusenosti.md`.
- **Hotový .docx, ktorý už používateľ otvoril alebo upravil, nikdy neprepisuj** – vytvor nový súbor
  alebo navrhni zmenu textom. Pred presunom súboru over `lsof`, či nie je otvorený vo Worde.

## 6. Rodinné dokumenty (skeny)
- Ukladaj do `dokumenty/<typ>/RRRR_typ_meno.pdf`: `rodne_listy/`, `sobasne_listy/`, `umrtne_listy/`,
  `domovske_listy/`, `ziadosti/`, `hroby/`, prípadne `fotky/`, `ine/`. Celé `dokumenty/` je v `.gitignore`.
- PDF skeny: obrázky vytiahni `scripts/pdf_nastroje.py obrazky <pdf> <prefix>` (netreba ghostscript),
  otoč `magick x.jpg -rotate -90 y.jpg`, čítaj výrezy. Viac skenov jedného dokumentu spoj
  `scripts/pdf_nastroje.py spoj vystup.pdf a.pdf b.pdf`.
- Čo z ktorého dokumentu vyťažiť:
  - **rodný list 20. storočia**: rodičia, ich vek → rok narodenia; od ~1950 aj **rodičia rodičov** (cenné!).
  - **sobášny list**: rodičia oboch snúbencov vrátane rodného priezviska matky, bydliská, svedkovia.
  - **úmrtný list**: dátum a miesto narodenia zomrelého. Rodičia v slovenských úmrtných listoch z 2. pol. 20. stor.
    často **nie sú** (skúsenosť: listy z r. 1969, 1986 a 2002 – ani jeden) – na rodičov radšej rodný alebo sobášny list.
  - **domovský list**: obec domovskej príslušnosti. Dieťa bez uvedeného otca malo **domovskú obec matky**
    → silná stopa, odkiaľ matka pochádzala. Domovské právo sa dedilo po otcovi, u žien po manželovi.
- Rozpory medzi rodinou a dokumentom zapíš do `udaje_od_rodiny.md`; dokument má prednosť, ale používateľ rozhoduje.

## 6b. Výstupy pre rodinu: strom potomkov, strom predpokladov, PDF, obrázok
Vejár predkov nestačí – rodina chce vidieť aj **potomkov** (kto s kým, deti, vnúčatá, nezosobášení partneri,
viac manželstiev). Nástroje sú v `tools/` tohto skillu, web stránky vo `web/`, ukážkové dáta v `priklady/`.
- **Inštalácia do projektu:** skopíruj `tools/*.py` do `<projekt>/tools/`, `web/*.astro` do `<projekt>/web/src/pages/`
  (a do menu v `web/src/layouts/Base.astro` pridaj `['/strom/', 'Strom']`, `['/predpoklady/', 'Predpoklady']`),
  `priklady/rodina.py` a `priklady/predpoklady.py` do `<projekt>/data/` a prepíš na skutočnú rodinu.
  Do `web/package.json` k skriptu `data` pridaj `&& python3 -I ../tools/rodinny_strom.py && python3 -I ../tools/rodinny_strom.py --predpoklady`.
- **Strom potomkov:** `data/rodina.py` → `python3 -I tools/rodinny_strom.py` → `web/src/generated/rodinny_strom.html`
  (stránka /strom/ s posúvaním a zväčšovaním) a `dokumenty/pre_rodinu/rodinny_strom.html` (na tlač, A3 na šírku).
  Široká vetva (napr. druhé manželstvo) sa dá vyčleniť do samostatného stromu: zväzok `strom="Nadpis"` + koreň `("a", "b")`.
- **Strom predpokladov:** `data/predpoklady.py` → `--predpoklady` → /predpoklady/ – pravdepodobné a nepotvrdené
  vetvy oddelene od overeného rodokmeňa (farebne: doložené / pravdepodobné / predpoklad).
- **PDF:** `~/.local/share/rodokmen-pdf/bin/python tools/pdf.py <in.html> <out.pdf> [A4|A3] [--na-sirku]`
  (Playwright; inštalácia v hlavičke `pdf.py`). Nepoužívať Brave; Vivaldi headless na macOS zamŕza.
- **Obrázok na tablet:** `… tools/strom_obrazok.py dokumenty/pre_rodinu/rodinny_strom.html out.jpg` – stromy v plnej
  veľkosti (PDF ich zmenšuje na šírku strany). Cez WhatsApp poslať ako dokument.
- Po každej zmene `rodina.py` pregeneruj **všetko**: web (`npm run data && npm run build`), PDF aj obrázok –
  rodina pozerá to, čo dostala.

## 6c. Sčítanie ľudu 1930 (Slovakiana) a slovenský web
- **Sčítacie hárky 1930:** `tools/slovakiana.py hledat "Obec" --rok 1930` → index hárkov obce (ulica, číslo domu, odkaz),
  `harok <cair-id>` → popis hárku. Nástroj je z forku jozefizso/rodokmen-skill, upravený: **snímky nesťahuje**
  (Slovakiana má pri hárkoch downloadable: false a v robots.txt Disallow pre content.slovakiana.sk). Hárok si pozri
  v prehliadači ako návštevník: otvor odkaz, tlačidlo „celá obrazovka“ (štyri šípky vpravo dole) a raz „−“ – vidno celú
  stranu; šípka vpravo = 2. strana. Medzi stránkami aspoň 10 s. Hľadať podľa mena Slovakiana nevie – zúž ulicu
  (rodinné spomienky, adresy z dokladov; ulice sa premenovávali, hlavne 1939) a prejdi jej domy.
  Do `tools/slusne.py` pridaj `"slovakiana.sk": (10.0, 10.0)` do LIMITY a `content.slovakiana.sk` do ZAKAZ.
- **Prvý objekt obce na Slovakiane = „Prehľad sčítacieho obvodu“** – zoznam čísel domov s menami majiteľov. Podľa neho
  nájdeš rovno hárok domu, netreba listovať všetky hárky. Sčítania 1939 a 1940 sú na Slovakiane len začiernené
  (osobné údaje skryté), nezačiernenú kópiu dáva SNA na žiadosť. Podľa hlásenia #161 v sarsonj/rodokmen-skill.
- **Web po slovensky:** prepínač SK/CZ – `reference/web_jazyk.md`. **Strom s rozbaľovaním vetiev:** `web/strom.astro`.

## 7. Iné slovenské zdroje
- **Hroby**: virtuálne cintoríny miest (Prešov – Technické služby mesta Prešov, cintorin@tsmp.sk) – dátumy, číslo hrobu.
- **Virtuálne cintoríny (virtualnycintorin.sk)** – vyše milióna zosnulých, len zapojené obce, hlavne 20. a 21. storočie.
  Uvádza **len dátum úmrtia a vek** (rok narodenia z veku = odhad ±1), ale pri ženách aj **rodné priezvisko**
  a kto leží v tom istom hrobe (manželia, rodičia, deti). Bez prihlásenia. **robots.txt zakazuje robotom `/zosnuli/`,
  `/hrob/`, `/obec/`** (stav 16. 11. 2026) – skriptom/curl len vyhľadanie mena (`/hladajz`, cez `tools/slusne.py curl`,
  len konkrétne mená); zoznam zosnulých a detail hrobu **otvorí používateľ sám** vo svojom prehliadači (Claude mu dá presné
  odkazy `/zosnuli/<id>?s=<meno>` z výsledku hľadania; automatizovaný prehliadač je tiež robot):
  - zosnulí podľa mena: `https://www.virtualnycintorin.sk/hladajz?s=<meno>` (`&r=1` hľadá aj podľa rodného priezviska);
    priezvisko **celé**, diakritika nevadí, namiesto krstného mena stačí iniciála („J Novak“). Výsledok = cintoríny
    s počtom nálezov; odkaz `/zosnuli/<id cintorína>?s=…` vypíše číslo hrobu, meno, dátum úmrtia a vek;
  - detail hrobu `/hrob/<id>` = všetci pochovaní v hrobe a miesto na mape; cintoríny v obci `/hladaj?s=<obec alebo PSČ>`.
  - Dátum úmrtia veď ako „podľa Virtuálne cintoríny“ (stav `prob`), kým ho nepotvrdí matrika alebo úmrtný list.
  - Podľa forku jozefizso/rodokmen-skill (MIT).
- **Noviny** (parte, nehody): Štátna vedecká knižnica (Prešov, Košice, B. Bystrica), digitálna knižnica Slovakiana.
- **Ulice** sa premenovávali (napr. Hlinkova → Stalinova → …) – adresu v dokumente porovnaj s dobou.
- **Vojnové obete 2. sv. v.**: Vojenský historický archív Bratislava, VÚA Praha (kartotéka), miestne pamätníky.
- **Sčítania**: Sáros 1869 (FS katalóg), uhorské súpisy.
- **Uhorské súpisy 1715, 1720 a 1828 – zadarmo, bez FamilySearch**: databázy Maďarského národného archívu
  https://adatbazisokonline.mnl.gov.hu („Az 1715. / 1720. / 1828. évi országos összeírás“). 1715/1720 = mená
  daňovníkov prepísané na karte obce, hľadá sa podľa priezviska; 1828 (Conscriptio regnicolaris, MNL OL N 26) = len
  snímky po obciach, hľadať podľa **starého maďarského názvu obce** (`reference/slovnik.md`). Súpis uvádza len hlavy
  domácností (poplatníkov), nie ženy a deti – je to stopa, kde rod žil, nie doklad príbuzenstva. Snímky len konkrétne,
  sťahovanie cez `tools/slusne.py`. Podľa hlásenia #161 v sarsonj/rodokmen-skill (mhaluska).

## 7b. Šetrenie tokenov
- **Čitateľ matrík na Haiku:** skopíruj `agents/rodokmen-ctenar.md` do `<projekt>/.claude/agents/` (po reštarte Claude Code
  je k dispozícii pomocník `rodokmen-ctenar`). Prezeranie viacerých snímok/registrov mu zadaj krátko (kód, kniha,
  snímky už stiahnuté v `pracovni/…`, koho hľadať); hlási do `pracovni/pom_<kód>/hlaseni.md` aj so zoznamom prezretých
  snímok. Haiku sa mýli hlavne v rokoch a číslach – nález vždy over sám na výreze. Podľa forku
  jozefizso/rodokmen-skill (MIT), upravené na Haiku.
- **Tri úrovne modelov (šetrí limit účtu):** čítanie snímok a registrov **vždy najprv Haiku** (`rodokmen-ctenar`), aj pri
  jedinej snímke. Mechanickú viackrokovú prácu (otvoriť knihu a stiahnuť snímky, rozdeliť strany, výrezy a rámčeky podľa
  daných súradníc, zapísať už overený nález cez `tools/zapis.py`, `kontrola.py`, uložiť) daj pomocníkovi na **Sonnete**
  (Agent, `model: "sonnet"`) s presným zadaním (cesty, nástroje, čo vrátiť – krátko). Hlavný model len plánuje, overuje
  nález na výreze v plnom rozlíšení a rozhoduje. Do chatu len výsledok, nie výpisy nástrojov. Prehliadač na jednom
  archíve smie mať naraz len jeden pomocník.
- **Po dokončení vetvy** zapíš STAV a denník, ulož a navrhni používateľovi `/clear` – dlhá konverzácia míňa najviac.
- **Fara obce v Čechách (Litoměřický kraj):** lexikón SOA Litoměřice jedným dopytom (skill rodokmen, `reference/metodika.md`).
- **Paralelne cez viac archívov:** na jeden archív naraz len jeden sťahujúci (prehliadač alebo skript), ale rôzne archívy
  môžu bežať súčasne (napr. FamilySearch v jednom okne a český archív na druhom stroji). Snímky z disku čítaj viacerými
  čitateľmi naraz, každý iná vetva. Pred sťahovaním pozri, či snímku už nemáš (mezipaměť, `pracovni/`) – v stiahnutých
  knihách sa pri ďalšej vetve objavia nové mená (kmotri, svedkovia, rodičia nevest).

## 8. Súkromie
Žiadosti, kontakty, skeny dokladov a snímky hrobov nikdy do gitu ani na web. Nemanželský pôvod, choroby,
príčiny smrti a žijúci ľudia – na web len so súhlasom (`kontrola.py` hlási CITLIVÉ).

## 9. Doplnky z forkov hlavného skillu (12/2026, MIT)
- **Hroby bez prehliadača – `tools/cintoriny.py`** (portál cintoriny.sk; z forku dano6/rodokmen-skill, pôvodne PR #117
  hlavného skillu): `hledat --prijmeni P [--rodne R] [--jmeno J] [--obec O] [--umrti-od X --umrti-do X]` → meno, narodenie,
  úmrtie, cintorín, `hrob <cintorín>:<hrob>`; `hrob <cintorín>:<hrob>` → sektor, rad, číslo a **všetci uložení v hrobe**;
  `hrbitovy "Obec"` → či je obec zapojená (veľké mestá áno, malé obce často nie). Hľadá od začiatku slova, bez diakritiky.
  Ide cez brzdu `slusne.py`; len konkrétne mená, žiadne prechádzanie celých cintorínov. Dátum 1. 1. býva zástupný
  (správa poznala len rok), dátum úmrtia sa môže líšiť od matriky (býva tam aj deň pohrebu). Je to evidencia správy
  cintorína, nie matrika → stav `prob`; hodí sa na to, **na ktorej matrike a v ktorom roku žiadať úmrtný list** a kto
  leží spolu (manželia, deti). Pri osobe, ktorej úmrtie archív ani matrika miesta narodenia nemá, skús mesto, kde žili deti.
- **Staršie uhorské pramene** (z forku peter-pfeifer/ck-pedigree):
  - MNL AdatbázisokOnline – **desiatkové súpisy E 159** (asi 1530–1700) a **dikálne súpisy E 158** (1536–1707) sú online
    len ako katalóg (župa, obec, rok, signatúra), **bez mien a snímok**; kópiu treba objednať v MNL OL podľa signatúry.
    Hľadaj maďarský názov obce alebo župy. Turecké súpisy („Oszmán összeírások“) majú len počty domácností; s menami
    vyšli niektoré knižne (Hungaricana Könyvtár – hľadanie v zväzku poľom „Keresés ebben a kötetben“).
  - Súpis 1828 má v MNL AI prepis a fulltext mien – nález vždy over na snímke (zamieňa podobné mená).
  - Hungaricana „Királyi Könyvek“ / Illésy – rýchla kontrola, či bol rod v župe zemiansky. Hungaricana odmieta
    automatické sťahovanie (403) – otváraj v prehliadači.
  - **Štátne archívy SR písomné genealogické rešerše nerobia** – ponúknu študovňu; úzky dotaz na jeden zápis niekedy
    vybavia. Stoličné (župné) súpisy a súpisy miest sú len v archíve (fondy žúp a miest).
  - **Kataster** (kataster.skgeodesy.sk/eskn-portal → Fyzické osoby): vlastníci podľa presného priezviska v katastrálnom
    území – dnešný stav, často žijúci ľudia (zapisuj len meno a rok); historické vložky online nie sú.
  - **Evanjelici pred 1783** bývajú zapísaní v rímskokatolíckej knihe; kalvínske fary zapisovali úmrtia svojich veriacich
    aj z filiálok – úmrtie kalvína hľadaj v reformovanej fare.
- **Berní rula 1654 (české vetvy) – `tools/bernirula.py`** (z forku miloslavPansky/rodokmen-skill): fulltext tlačenej
  edície a generálneho registra v Krameriu NK ČR, len úryvky z verejného vyhľadávania, cez brzdu a medzipamäť.
  `obec "<Obec>" "<filter>"` vypíše hospodárov vsi (filter = panstvo alebo strana zväzku, keď je obcí toho mena viac);
  `hledej '<výraz>' GR`, `davka <súbor>`. Skratka pred stranou = kraj (Li Litoměřický, Bo Boleslavský, Sl Slánský…).
  OCR komolí mená a nie každá obec sa nájde (skús iný tvar názvu). Je to stopa, kde priezvisko v roku 1654 bolo – nie doklad.
- **SOA Litoměřice** (z forku mplisek/rodokmen-skill): obrázkový server `images.soalitomerice.cz` po sérii snímok bez
  pauzy vracia 429 (blokácia hodiny; raz po vypršaní hneď 503 a ďalších 8 h). Sťahuj po jednej snímke s pauzou ≥ 10 s,
  po blokácii začni jednou snímkou. Aplikácia badateľne blokuje už po 25–100 rýchlych krokoch a hlási to stránkou „!“
  s HTTP 200 – kontroluj obsah, nie stavový kód; po blokácii 35 minút nič.
- **Stránky Kalendár a Mená po slovensky** (z forku xkraust/rodokmen-skill, pôvodne PR #238 hlavného skillu, autor arcao):
  `web/kalendar.astro` a `web/mena.astro` skopíruj do `web/src/pages/`, `web/zivoty.js` do `web/src/lib/` a do menu
  v `web/src/layouts/Base.astro` pridaj `['/mena/', 'Mená'], ['/kalendar/', 'Kalendár']`. Kalendár ukazuje narodenia,
  krsty, svadby, úmrtia a pohreby predkov podľa dňa v roku (len presné dátumy, bez žijúcich); rozumie aj slovenským
  faktom „* (krst) …“, „† (pochovaný) …“. Mená = ktoré krstné mená sa v rodoch dedia.
