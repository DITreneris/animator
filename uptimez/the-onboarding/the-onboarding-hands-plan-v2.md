# The Onboarding v21: rankų planas v2 (vienas žmogus = viena ranka)

7 Dec. Tomas: „KODEL TAM PACIAM ZMOGUI SKIRTINGAI PAISAI RANKAS“, „planuok detaliai“. Kodas nekeičiamas, kol Tomas
nepatvirtina 1–3 žingsnių lapų. Nerenderinama. Darbai vyksta šakoje `uptimez-onboarding-v21`, ne main. v19 pin
lieka md5 identiškas.

## 0. Ką radau (išmatuota, 7 Dec 17:15)

| Žmogus | Kas jo rankai perduoda plotį | Plotis | Kanono lapas |
|---|---|---|---|
| Don | `rv_hands.arm_tapered` 19,5 × mano `SCALE` 1,25 | 24,4 | vyras 17 |
| Pam | tas pats Don'o kelias (vyriškas plotis) | 24,4 | moteris 15 |
| Pam ant grindų | `pam_floor` → `wrap_palm` | 11,7–12,3 | `wrap_palm` = 0,8 × 15 |
| Pam telefonas | Sofíos `_grip_tablet`, mastas 1,1 | — | `phone_grip` s = 15/17 × 0,62 |
| Sofía | `sofia_v4` 15 × 1,25 | 18,75 | moteris 15 |
| Klientas | `client_ob.HAND` 24 → /0,6 × 0,8 × 1,25 × mano `SIZE` 0,8 | 32 | vyras 17 × jo rigo mastas |
| Klientas 3.1 | `clutch`, kadro kode | 16 | vienas plotis |
| Klientas 10.2 | įklijos `palm`, kadro kode | 54 | vienas plotis × įklijos mastas |
| Klientas, ritinys | `_hand_on_roll` | 16 / 56 | vienas plotis |
| Don, ritinys | `acts_ob.don` → `wrap_palm` | 13,9 | 0,8 × 17 |

Pataisau, ką sakiau 17:11: Kliento 22,7 yra rankos kišenėje plotis (rigas ten perduoda 17), o ta ranka nepiešiama. Visos
matomos jo „kit.HAND“ rankos turi vieną plotį, 32. Kliento problema ne ta, kad jam nupiešti du pločiai: jo plotis
nesusietas su kitais. 3.1, 10.2 ir ritinio rankos turi savo, kadro kode įrašytus skaičius.

Kanonas savo dydžių lentelę jau turi (`bp_hand_rows_films.py`, lapas `bp_hand_rows_films_v2.png`), ir aš jos nenaudojau:
`hands_ps.draw` w; `clutch` w; `pinch` w; `wrap_palm` 0,8·w; `phone_grip` s = w/17·0,62; `board_two` w;
`tap_insert` w; vyras 17, moteris 15. Mano `SCALE` 1,25, `SIZE` 0,8 ir `WRAP` 0,95 yra sugalvoti skaičiai.

## 1. Etalonas: ne mano akis (tik matavimas, kodo nekeičiu)

1. Iš užrakintų Pick a Side ir The Double Agent kadrų nustatau, kokio dydžio rankos išleistose serijose:
   - kiekvienam žmogui (Don, Pam, Sofía, Klientas: DA 3.3, 6.6, 7.3);
   - santykis = rankos plotis per krumplius (pikseliai) ÷ to žmogaus galvos plotis tame pačiame piešinyje;
   - matuoja vaizdo patikra: kanono rankos piešiamos vėliavos spalva (kaip `qa_ob_picture`), galva matuojama pagal veido
     apskritimą;
   - ne mažiau kaip 10 piešinių žmogui, nurodau medianą ir sklaidą.
2. Tas pats kanono eilučių lape (17/15) su kit galva, kad būtų matyti, ar išleistos serijos sutampa su kanonu.
3. **Pristatau:** lentelę ir PNG lapą `hands_ref_v1.png`, kiekvieno žmogaus ranka šalia galvos, PS, DA ir kanono
   lapas greta. **Tomas pasirenka vieną santykį kiekvienam žmogui.** Jei PS/DA nesutampa su kanono lapu, sprendžia
   Tomas, ne aš.

## 2. Funkcijų dydžių lentelė (iš kanono, patikrinta piešiniu)

1. Kiekviena funkcija, kurią naudoja filmas, nupiešiama su tuo pačiu w (17 ir 15), kaip tai daro kanono lapas:
   `quiet`, `point`, `point_t`, `palm`, `fist`, `clutch`, `pinch` (`reach`/`grip`/`hold`), `wrap_palm` (`back` +
   `front`), `phone_grip` v4c, `tap_insert`, `board_two`, `insert_cuff` + `palm`.
2. Kiekvienai išmatuoju nupieštą krumplių plotį. Daugikliai imami iš kanono lapo (0,8 `wrap_palm`, w/17·0,62
   `phone_grip`), ne sugalvojami.
3. Jei kuri nors funkcija su kanono daugikliu skiriasi nuo `quiet` daugiau nei 5 %, kanono netaisau. Įrašau ir
   parodau Tomui.
4. **Pristatau:** `hands_fn_sizes_v1.png`, visos eilutės vienoje eilėje, abiem pločiais, su išmatuotais skaičiais.

## 3. Dabartinė būklė per visą filmą (vienas žmogus, visi kadrai)

1. Vartas `qa_ob_hand_size.py` (naujas, tik skaito). Kiekvienam iš 922 piešinių ir kiekvienai rankai užrašo: kas,
   funkcija, eilutė, kodo vieta, rankos plotis ÷ galvos plotis.
2. PNG `hands_by_person_v1.png`: vienas stulpelis kiekvienam žmogui. Jo rankos iš kiekvieno kadro iškirptos ir
   sulygintos pagal jo galvos dydį, kadrų tvarka, su kadro numeriu. Čia akimis matyti kiekvienas šuolis (Pam 24 → 12 →
   telefonas).
3. Sąrašas: kiekviena vieta, kur santykis nukrypsta nuo 1 žingsnio etalono daugiau nei ±8 %, ir kodo eilutė, kuri ją
   piešia.
4. **Pristatau:** lapą ir sąrašą. Tai „prieš“ būklė; tie patys lapai bus „po“.

## 4. Kodas (tik po Tomo „tvirtinu“ ant 1–3)

### 4.1 Vienas plotis kiekvienam žmogui
- `ob_hands.WIDTH = {"don": …, "pam": …, "sofia": …, "client": …}`, skaičiai iš 1 žingsnio, kiekvieno rigo
  vienetais. Kliento rigas kitokio masto (`HEAD` 1,10, kaulai 63/60 prieš kit 48), todėl jo skaičius išvedamas iš
  santykio su galva, ne perrašomas 17.
- Viena funkcija `w_of(who, row)` = `WIDTH[who]` × kanono daugiklis iš 2 žingsnio. **Visi** rankų kvietimai filme
  plotį ima tik iš jos.
- Išmetami: `SCALE`, `SIZE`, `WRAP`, `hand_r / 0,6 × 0,8` kelias, `client_limb` savas plotis.

### 4.2 Kiekvienas skaičius kadro kode
Kiekvienas iš šių pakeičiamas `w_of(...)` × to kadro mastas:
- `s3_1` `clutch` 16;
- 10.2 `palm` 54 ir `insert_cuff` 56;
- `_hand_on_roll` 16/56;
- `acts_ob.don` `wrap_palm` 13,9;
- `pam_floor` `wrap_palm` 11,7/12,3;
- Sofíos `_canon_pearl` 15·1,25;
- `_grip_tablet` 1,1;
- `ob_sofia_sheet` įklijos (pinch 30, `device_insert` 1,8);
- 6.3/6.4 `tap_insert` 27;
- 6.8 `clutch` 26.

Įklijos mastas = to paties daikto dydis įklijoje ÷ jo dydis pilname kadre (planšetė, juostelė, pakas). Taip ranka su
daiktu įklijoje išlaiko tą patį santykį kaip pilname kadre.

### 4.3 Pam telefonas / planšetė
- Pam laiko per `hv.phone_grip` su savo pločiu, ne per Sofíos `_grip_tablet`.
- **Tomas, 7 Dec 17:19: „palikti telefoną“.** Pam (ir Sofía) laiko telefoną, `phone_grip` v4c su s = w/17 × 0,62
  iš to žmogaus pločio. Planšetės dydžio nėra, naujo darbo nėra.

### 4.4 `ob_hands.py` sumažinamas iki to, ką leidžia kanonas
Lieka tik:
- rigų „hook'ai“: Kliento `limb` maršrutas į `hands_ps`, kaip `rv_hands.CLIENT_CANON`; Sofíos rankos maršrutas;
  `pam_mf` dvigubo piešimo užtvara; robotas su savo griebtuvais;
- `WIDTH`, `w_of`;
- darbų lentelė (4.5).

Rankų perėmimo logika (`PLAN`, eilučių pakartotinis naudojimas tame pačiame taške) pakeičiama darbų lentele.
Kairė/dešinė lieka per `hands_lr` (kanono), mano `screen_side` lieka tik kaip rigo vertimas į ekrano pusę.

### 4.5 Darbų lentelė kaip kodas
- `ob_jobs.py`: kadras → [(kas, kuri ranka, eilutė)], iš v1 lentelės B skyriaus su 7 Dec pakeitimais. Jokių naujų
  eilučių.
- Kiekvienas kadras eina per `canon_hands.shot(label, jobs=n)`. Vartas (kaip `da_hand_gate`) atmeta:
  - ranką, kurios nėra kadro sąraše;
  - kitą eilutę, nei įrašyta;
  - trūkstamą ranką;
  - papildomą ranką.

## 5. Vartai (kiekvienas su plantu, kuris turi kristi, prieš juo pasitikint)

| Vartas | Ką tikrina | Plantas (turi kristi) |
|---|---|---|
| `qa_ob_hand_size` (naujas) | kiekvienam žmogui rankos/galvos santykis ±8 % nuo etalono, kiekviename piešinyje | dabartinis v21 failas (Pam 24,4, Pam ant grindų 12) |
| tas pats, tęstinumas | tas pats žmogus per kirpimą tarp kadrų: santykio šuolis ≤5 % | Pam 8.5 → 9.1 dabartinėje būklėje |
| `qa_ob_jobs` (naujas) | 4.5 sąrašas | papildoma ranka 3.1 (v21 išleistos būklės) |
| `qa_ob`, `qa_ob_hands`, `qa_ob_picture`, `qa_ob_frame`, kairė/dešinė | kaip iki šiol | jų plantai |
| v19 pin | md5 identiškas | — |

Vartas, kurio plantas nekrenta, neskaičiuojamas.

## 6. Kur ranka liečia daiktą ar kitą ranką (dydis keičia kontaktą)

Ranka bus mažesnė, todėl kontakto taškai skaičiuojami iš funkcijos kontakto taško (`RIM_X`, `GRIP_AT`), ne iš rankos
centro. Po pakeitimo kiekvieną perziūriu pilnu 540 dydžiu:
- 1.5a: delnai po rėmeliu;
- 2.1/2.2: rankų paspaudimas, tarpas;
- 3.1: Kliento planas, `clutch`, matosi riešai;
- 3.7–3.9: perlas `pinch`;
- Sofíos aplankas `pinch` už kampo;
- 4.3: ritinio perdavimas;
- 6.1: planšetės perdavimas;
- 6.3/6.4: bakstelėjimas;
- 6.7/6.8: CV ir pakas;
- 7.1: kortelė;
- 8.5–10.5: juostelė `pinch` ir ryšulys `wrap_palm`;
- 10.2: juostelė ant delno.

## 7. Peržiūra prieš siunčiant Tomui

1. Pirmiausia žiūriu žmogų per visą filmą (`hands_by_person` „po“), tada kadrus.
2. Kiekvieną pakeistą kadrą peržiūriu 540 dydžiu ir 270 juostoje: v19 | dabar.
3. Ar ranka 270 juostoje dar skaitosi (kanonas: filmo dydžiu ranka yra siluetas). Jei kuri nors ranka tampa
   neįskaitoma, nedidinu jos iš akies, o rašau Tomui.
4. Siunčiu:
   - `hands_by_person` prieš ir po;
   - pakeistų kadrų lapus;
   - 270 juostą;
   - vartų rezultatus su plantais.

## 8. Ko nekeičiu

- v19 pin;
- Tomo v21 pasirinkimus (1.5 rehang, VISITOR, 3.1, 5.1, 2.2, Pam klūpėjimas, 4.1 rankos žemyn);
- bendrų modulių (`client_ob.py`, kurį `client_of` skaito kaip tekstą; `hands_ps.py`; `of_cast.py`);
- kanono failų (uptimez repo).

## 9. Sustojimas

Jei po dviejų pilnų patikrų klaidų nemažėja, sustoju ir rašau, kas ir kodėl (kanonas §0.7). Tas pats klaidingas
skaitymas tris kartus keičia gestą, ne dydį.

## Tvarka ir Tomo patvirtinimai

| # | Darbas | Rezultatas | Tomas |
|---|---|---|---|
| 1 | etalonas iš PS, DA ir kanono lapo | `hands_ref_v1.png` + lentelė | renkasi santykį kiekvienam žmogui |
| 2 | funkcijų dydžiai | `hands_fn_sizes_v1.png` | tvirtina |
| 3 | dabartinė būklė | `hands_by_person_v1.png` + sąrašas | mato klaidas |
| 4.3 | planšetė | — | **telefonas** (17:19) |
| 4–6 | kodas, vartai, kontaktai | — | — |
| 7 | „po“ lapai | `hands_by_person_v2.png`, kadrų lapai, 270 | „renderink“ arba pataisos |

## Rezultatai: 1–3 žingsniai (7 Dec 17:40, tik matavimas, kodas nepakeistas)

Matuoja `src/qa_ob_hand_size.py` (naujas, tik skaito): kiekvienas rankos funkcijos kvietimas su dydžiu kanono vienetais ir
kiekviena galva, abu ekrano pikseliais; ranka priskiriama žmogui pagal odos spalvą, galva = artimiausia tos spalvos galva.
Onboarding: visi 922 piešiniai (3245 rankos). PS: 114 piešinių (835 rankos). DA: scenų build'ai, 2 piešiniai/s (1313 rankos).
Lapai: `hands_ref_v1.png`, `hands_fn_sizes_v1.png`, `hands_by_person_v1.png`.

**Pataisau, ką sakiau anksčiau:** Pam ant grindų nėra „dvigubai mažesnė“: kanono vienetais jos `wrap_palm` yra 0,232,
o eilutės 0,244 (−5 %). Kliento „dviejų pločių“ nėra (kišenės ranka nepiešiama). Tikrieji skirtumai yra žemiau.

### 1. Etalonas (rankos w ÷ galvos plotis, medianos)

| | Kanono klasių lapas* | Pick a Side | The Double Agent | Onboarding v21 dabar |
|---|---|---|---|---|
| Don | 0,170 | 0,244 | 0,244 | 0,244 |
| Pam | 0,150 | 0,241 | 0,212 (lib v4), 0,241 (hands_ps) | 0,244 |
| Sofía | 0,150 | — | 0,185 | 0,187 |
| Klientas | 0,170 | 0,300 (cartoon_hand, ne kanono) | 0,226 | 0,303 |

\* Klasių lape galvos nėra: 0,17/0,15 yra mano prielaida (kit galva r 50, scale 1). Visos išleistos serijos turi Don
0,244: `hands_ps.hand` ×1,25 ir rankos funkcijos 17×1,15. Pick a Side Pam buvo tokio pat dydžio kaip Don.

### 2. Funkcijų dydžiai
Kanono dydžių taisyklė (wrap 0,8 w, phone s = w/17·0,62) duoda panašų dydį: sqrt(ploto) prie w 17 yra nuo 12,3 (`clutch`)
iki 17,5 (`pinch` su riešu). Kanono daugikliai tinka. Klaidos ne funkcijose, o tame, koks w joms perduodamas.

### 3. Tikri skirtumai Onboarding v21 (±8 % nuo to žmogaus medianos)
| Kas | Kur | Santykis | Kodas |
|---|---|---|---|
| Pam | telefonas 1.1, 1.2, 5.1, 6.1 | 0,288 (+18 %) | `sofia_ob.py:255/258 _grip_tablet` (Sofíos funkcija, mastas 1,1) |
| Sofía | telefonas 6.1, 6.2, 9.1 | 0,288 (+54 %) | tas pats `_grip_tablet` |
| Klientas | 3.1 `clutch` | 0,210 (−31 %) | `ob_anim.py:1033/1034 s3_1` (w 16 įrašytas) |
| Klientas | 7.1 kortelės `pinch` | 0,324 (+7 %) | ribinis |
| Tarp žmonių | Pam = Don (0,244); Sofía 0,187; Klientas 0,303 (+24 % už Don) | | `rv_hands.arm_tapered` w 17 visiems; `ob_hands` `SCALE`/`SIZE` |
| Įklijos (galvos nėra) | 6.3/6.4: Sofíos `phone_grip` w 199 px, Kliento `tap_insert` 114 px tame pačiame kadre: jo ranka 0,57 jos, o pilnuose kadruose 1,6 jos | | `ob_sofia_sheet.py:143/154`, `ob_anim.py:1353` |
| Įklijos | 6.8: Sofíos `pinch` 95 px, Kliento `clutch` 104 px: 1,09, pilnuose kadruose ~1,6 | | `ob_sofia_sheet.py:74`, `ob_anim.py:1439` |
| Įklija | 10.2: Kliento `palm` 172 px, viena, lyginti su juostelės dydžiu (4.2 žingsnis) | | `ob_anim.py:1661` |

### Tomui pasirinkti (prieš 4 žingsnį)
Vienas santykis kiekvienam žmogui. Siūlau:
- Don 0,244 (visos išleistos serijos);
- Klientas 0,244, kaip Don (vyras, DA 0,226);
- Pam ir Sofía 0,215 (moteris = 15/17 vyro: 0,244 × 15/17).

Kitas variantas: kanono lapo 0,17/0,15. Tada visų rankos ~30 % mažesnės nei visose išleistose serijose.

**Tomas, 7 Dec 17:41: pasirinko siūlymą.** Don 0,244, Klientas 0,244, Pam 0,215, Sofía 0,215 (rankos w ÷ galvos plotis,
kanono vienetais; visur ±8 %, per kirpimą ≤5 %).

## Kairė ir dešinė (7 Dec 17:55, tikrinta prieš 4 žingsnį; `/tmp/hs/lr_check.py`)

- Daugiau nei dvi rankos vienam žmogui: 0 piešinių iš 922.
- Kanono kairės/dešinės vartas (`hands_lr.check`, visos `hands_ps` eilutės): 0 klaidų.
- Už to vartų (jie nemato `pinch`, `wrap_palm`, `clutch`, `phone_grip`), pusė lyginta su alkūnės puse:
  - `clutch` 3.1, Sofíos `pinch` (aplankas, perlas), `phone_grip` (nykštys į laikantįjį): teisingai;
  - `wrap_palm` (kanone `arm` = pusė, į kurią išeina dilbis): 3.12, 4.2, 4.3, 4.4, 8.5–10.5 apžiūrėti, teisingai;
  - **klaidos:** 7.1 Kliento kortelės `pinch` (12 piešinių), 8.5 (6) ir 9.1 (4) Pam juostelės `pinch` piešti priešinga
    puse. Abiejų priežastis `ob_hands.pinch`: jis perduoda kit alkūnės lenkimo ženklą (`e[4]`), o ne ekrano pusę.
    Kanonas būtent dėl to įspėja („`of_cast.quiet_hand` passes kit's elbow-bend sign instead“).
- **4.0 (prieš dydžius):** `ob_hands.pinch` imti ekrano pusę iš to paties `screen_side`, kaip eilutės. Naujas vartas
  (`lr_check` → `qa_ob_hand_size` dalis): rankos, kurių nemato `hands_lr`, pusė lyginama su alkūnės puse. Plantas: dabartinė 7.1.
- Įklijos (6.3, 6.4, 6.8, 10.2): galvos nėra, apžiūrėtos akimis. Vienas laikymas, viena ranka, pusės atitinka kraštą,
  iš kurio ateina ranka.

## Padaryta (7 Dec, po „tvarkom“; kodas pakeistas, neužfiksuota, nerenderinta)

- `ob_hands.py`: `SCALE`, `SIZE`, `WRAP` išmesti. `TARGET`, `HEAD_LOCAL`, `rig_w`, `w_here`, `note` (įklijos
  inkaras); `hand()`, `pinch()`, `wrap_front()`, `clutch()` ima vieną dydį. `pinch()` ima ekrano pusę (4.0).
  `pinch_contact()`: daiktas pradedamas tarp pirštų galiukų.
- `sofia_ob.py`: perlas, aplankas, telefonas iš vieno dydžio (`phone_grip` s = w/17·0,62). `_grip_tablet(body_x=)`:
  Pam nykštys į jos vidurį (vartai rado: 1.2, 5.1, 6.1 nukreiptas nuo jos).
- `acts_ob.py`: Pam planšetė su `body_x`; jos juostelė iš `pinch_contact` (buvo nuo riešo, po ranka).
- `ob_anim.py`: 3.1 `clutch` (buvo 16); 6.3/6.4 piršto dydis pagal Sofíos laikymą, pagalvėlė ant atspaudo vietos
  (išmatuota: 0,42 w, 0,21 w); 6.8 pagal jos pinch (30); 7.1 kortelės kampas tarp pagalvėlių; 10.2 delnas 72 (iš juostelės
  mastelio, 10.1 → 10.2 ×5,06); Sofíos ženkliukas `dx` −14 (3.7–3.9 didesnė ranka dengė „ÍA“).
- `ob_sofia_sheet.py`: įklijos laikymas yra mastelio inkaras.
- Vartai: `qa_ob_hand_size check` 0 (plantas: 1899 klaidų dabartinėje 17:40 būklėje); `qa_ob_hands` 0; `hands_lr` 0;
  `qa_ob` švarus; `qa_ob_picture` 0 (plantas 498); `qa_ob_frame` 0 (plantas 35); v19 pin 0 / 922 pakitusių.
- Medianos dabar: Don 0,244, Klientas 0,246, Pam 0,215, Sofía 0,215 (visos rankos ±2 %).

## Regresijos (Tomas 7 Dec 18:27: „nebera perlo ciupinejimo, clientas ieina kreivai“)

Abi atsirado 7 Dec kanono pass'e (prieš dydžių planą), ne per dydžius; nė vienas vartas jų nematė:
- **Perlas 3.7–3.9:** v19 `hold_pearl` sukdavo riešą (±0,13 rad pagal `ROLLING`) ir perlą tarp pirštų (×1,1). Kanono
  `_canon_pearl` `ROLLING` nenaudojo, o pinch'as perlą uždengė. Dabar riešas sukasi (nuo ženkliuko), poza `grip`/`hold`,
  perlas nupieštas tarp pagalvėlių.
- **Klientas 1.1 (ir „offer“):** ritinys po ranka eina išilgai dilbio į ranką; v19 rutulys jį uždengdavo. Kanono pass'as
  jam davė `quiet`, ir ritinys kabojo šalia rankos. Dabar `fist`, apgniaužęs ritinio galą, kuris kyšo žemiau.
- Kodėl praleista: vartai tikrino ranką (eilutę, pusę, dydį), bet ne darbą (ar ranka laiko tą daiktą, ar juda kaip v19).
  Prieš/po lapuose žiūrėjau rankas atskiruose kadruose, ne judesį, ir lyginau su 17:40 būkle, ne su v19.

## Klientas atstatytas (Tomas 7 Dec 18:40: „KODEL ... SUPISAI KLIENTO RANKAS“)

Mano klaida: Kliento 0,244 (to paties kaip Don) siūliau pagal galvą, nepažiūrėjęs, kad jo rigo rankos dvigubai storesnės
(dilbis 39 prie galvos 107). Ranka išlindo iš rankovės plonesnė už rankogalį. Įklijose „santykis su Sofía“ jo pirštą 6.3,
6.4, kumštį 6.8 ir delną 10.2 išpūtė. Atstatyta į v21 dydžius, kuriuos Tomas matė po 7 Dec recenzijos: pilni kadrai
0,303; 6.3/6.4 `tap_insert` 27 (pagalvėlė lieka ant atspaudo vietos); 6.8 `clutch` 26×1,25; 10.2 delnas 54. Vartų
įklijų santykio taisyklė išjungta; dydžio vartai Klientui laukia 0,303.

## Palyginimas su v19 (7 Dec 18:55–19:15)

Visi 922 piešiniai v19 ir dabar; „judėjo v19, nejuda dabar“ kaukė kiekvienam kadrui; juostos. Rasta: 1.4, 3.9, 5.1 Don
rankos ties diržu → nukarusios; 10.3 laikrodžio pakėlimas → ranka prie krūtinės nuo pradžios; 3.7–3.9 Sofíos aplankas
didelis kadre; 5.4 laikrodis per krūtinę (alkūnės recenzija). Kiti skirtumai yra Tomo v21 pasirinkimai (1.5, 4.1, 6.3/6.4,
8.5). Tomas: grąžinti tik 10.3. Padaryta: iš kišenės į šoną per tris piešinius, laikrodis ištiestoje rankoje kaip v19,
žemiau (alkūnė 136°, v19 161° buvo recenzijos „gumulas“), pro VISITOR (pirmas bandymas per krūtinę jį dengė, sustabdė qa_ob).
