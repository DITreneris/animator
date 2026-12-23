> **1-a kilpa uždaryta 23 gruodžio (v10, 46,9 s, 1080).** Toliau: `daddys-home-loop2-reuse-v1.md`. Žemiau planas, koks jis buvo darbo pradžioje.

# Daddy's Home, 1-a kilpa: planas į mūsų biurą su Gemini rankomis (v1, 22 gruodžio)

Kilpa „ne tas žmogus“, 44,5 s, 46 kadrai. 2-os kilpos neliečiam, kol ši nebaigta. Vaizdas: `daddys_home_loop1_office_cameras_v1.png` (vietos ir 10 kamerų, veikėjai siluetais).

## 1. Kas keičiasi ir kas lieka

| Keičiasi | Lieka |
|---|---|
| Kambarys: mūsų biuras (uptimez *The Blueprint*, `bp_set.py`), 9:16 kaip „Approved.“ (E16) | Istorija, kadrų tvarka, trukmės, balsai |
| Kameros ir vietos (10 kamerų, 4 skyrius) | Mamos veidai, rankos ir pozos, kurias jau sutvarkėm |
| Rankos: Gemini iškarpos (5 skyrius) | Kilpos sujungimas: DAD skambina → DAD skambina |
| Burbulai: iš naujo pagal burbulų taisykles, nes keičiasi vietos | Tekstai burbuluose |
| Vardo kortelės ant drabužių nuimamos (tavo 5A) | Kostiumai, sostas, $49,999 etiketė |

Kambaryje nieko nestumiam ir nieko nepiešiam iš naujo. Įdedam tik du daiktus, abu į E16 patvirtintas vietas: sostą (430, 478) ir kavos aparatą ant stalo (806). Geltonos juostos, REVIEW etiketės ir Tėčio kėdės nededam: jos iš vėlesnių serijų.

## 2. Kodėl tai įmanoma

- Sostas filme stovi ties x 452, mūsų biure ties 430. Dydžiai tie patys (Donas 0,60).
- E16 jau turi 9:16 kameras, sosto ir aparato vietas ir Gemini rankų dėjimo kodą (`rv_gemini_hands.py`).
- Bandymas padarytas: visi 10 kampų sudėti su tikrais šio filmo veikėjų dydžiais.
- Kartu dingsta grindų spalvos juosta apačioje, kurią filmas turėjo nuo v7.

## 3. Žingsniai

Po kiekvieno žingsnio parodau paveikslus ir laukiu „tinka“. Video tik 6 žingsnyje.

| # | Darbas | Ką gausi | Kada laikom padaryta |
|---|---|---|---|
| 1 | **Tuščias biuras ir kameros (padaryta, patvirtinta; kodas `src/dh_office.py`).** Dienos šviesa, sostas, aparatas (sugedęs / veikia), 10 kamerų | 10 kadrų be žmonių | karūna, etiketė ir portretas sveiki arba visai už kadro |
| 2 | **Žmonės į vietas (patvirtinta; `src/dh_loop1.py`).** Visi 38 kambario kadrai su veikėjais | lentos lapas | niekas nenukirptas, veidai ne po programėlės mygtukais, tas pats žmogus toje pačioje vietoje po kirpimo |
| 3 | **Gatavos Gemini rankos (patvirtinta; `src/dh_gem_hands.py`).** Mama (7 kadrai), Donas (4 pozos iš E16) | senos ir naujos rankos greta | viena ranka vienam riešui, spalva ir linija kaip Dono |
| 3b | **Dono veidai (patvirtinta; `src/dh_don_faces.py`).** 23 kadrai, veidai iš bibliotekos v2 | veidų lapas | žvilgsnis į tą pačią pusę kaip filme, kalbant juda burna |
| 4 | **Trūkstamos rankos (padaryta).** Darbo kadras ir promptas, po vieną; tu generuoji, aš iškerpu ir uždedu | 13 pozų, 5 skyrius | „tinka“ kiekvienai pozai |
| 5 | **Burbulai ir smulkmenos (patvirtinta; `src/dh_loop1_say.py`, `src/dh_loop1_film.py`).** Vietos iš naujo, garai, filtro skrydis, „POP!“ | visa lenta su burbulais | burbulų patikra be klaidų, etiketės neuždengtos |
| 6 | **540 video su garsu (v1 padarytas, laukia „tinka“).** Skambutis ir kambario fonas per sujungimą | kilpa mp4 | sujungimas švarus vaizdu ir garsu |
| 7 | **Du nematę žiūrovai be garso**, tada pataisymai | jų atpasakojimas | abu supranta bent 4 iš 5 įvykių |
| 8 | **1080 originalas**, šaka `animator` repo | galutinis failas | garsumas, spalvos ir kadrų skaičius pagal standartą |

3 ir 4 žingsniai gali eiti kartu: kol dedu gatavas rankas, tu jau gali generuoti pirmas trūkstamas.

## 4. Kadrai pagal kameras

| Kamera | Kadrai | Kas kadre | Pastaba |
|---|---|---|---|
| A | 0.2a, 0.2a', 0.2b, 0.2c, SIT | Donas soste | SIT ir 0.2a ta pati kamera: kilpa užsidaro tame pačiame kadre |
| B | 0.4, 0.5b, 0.6, 0.7b | Donas su telefonu | |
| C | 5.1, 6.2, 7.3b | meistras, robotas | meistras įeina pro mūsų stiklines duris; robotas savo vietoje prie durų |
| D | 5.2, 5.3, 6.3 | Mama, Donas, Sofía | 5.3 ir 6.3 ta pati vieta, arčiau |
| E | 5.4, 5.4'', 7.2a ×3, 7.8 | Pam, aparatas | Pam savo vietoje už stalo, aparatas jai prie alkūnės |
| F | 6.1, 6.1', 6.1'', 6.4 | meistras, Donas | 6.4 arčiau, per Dono petį |
| G | 7.1a, 7.1c, 7.4, 7.6 | meistras, aparatas, Pam | meistras stovi **dešinėje** aparato pusėje (dabar kairėje), kitaip uždengtų Pam |
| H | 7.1a', 7.2b | Donas, Sofía, Mama | filtras skrenda iš dešinės į kairę, nuo stalo į sostą |
| I | 7.3, 7.5, 7.7 | Donas su filtru | |
| J | 8.2, 8.2', 8.2'', 8.2''' | Mama ir Donas | nykščio ir kaktos padėtis perkeliama tiksliai |

Be kambario (perkeliam kaip yra): 0.1, 0.3, 0.5a, 0.7a, 5.4', 7.1b, 8.1, 11.7.

## 5. Rankos

### Jau turim

| Kas | Iškarpa | Kadrai |
|---|---|---|
| Mama | visos (biblioteka v1) | 5.2, 7.1a', 7.2b, 8.2, 8.2', 8.2'', 8.2''' |
| Donas, rankos žemyn | D-stand | 7.3, 7.7, 8.2, 8.2'', 8.2''' |
| Donas, delnai į šalis | D-palms | 6.1, 6.1', 6.1'', 6.3, 7.5; bandom ir 0.2b |
| Donas, vienas delnas | D-52 | 5.3 |
| Donas, pakeltas delnas | D-510 | 8.2' |
| Donas, rankos už galvos | nereikia, plaštakų nesimato | 0.2a, 0.2a', SIT |
| Robotas | jo paties griebtuvai | 5.1, 6.2, 7.3b |

Iškarpa galioja tik savo pozai, todėl 5.3, 6.1–6.3, 7.5 ir 8.2' Dono rankos pasukamos į turimą pozą. Prasmė lieka ta pati.

### Trūksta: 13 pozų, svarbiausios pirma

Po 2–3 žingsnio liko 4: Nr. 2, 3, 10 ir 11. 23 gruodžio Nr. 2 ir 10 uždėti (viena ranka abiem), Nr. 3 (Tėtis) irgi uždėtas; Nr. 11 (meistro ranka su šepečiu) irgi. Rankos baigtos. Kitos uždėtos iš jau turimų Gemini rankų.

| # | Kas | Poza | Kadrai | Ekrane | Pavyzdys bibliotekoje |
|---|---|---|---|---|---|
| 1 | Meistras | viena ranka laiko lagaminėlį, kita žemyn | 5.1, 6.1 ×3, 6.4 | 6,0 s | sargybinių D1, D14 |
| 2 | Donas | telefonas rankoje | 0.4, 0.5b, 0.6 | 5,0 s | telefono eilutė `phone_grip` |
| 3 | Tėtis | abi rankos laiko planšetę (stambiai) | 0.3, 0.5a, 0.7a | 4,1 s | Tėčio A (verslas), žiedas |
| 4 | Pam | geria iš puodelio | 7.8 | 2,1 s | P-D14 |
| 5 | Meistras | abi rankos žemyn | 7.1a, 7.4 | 1,8 s | sargybinių D1 |
| 6 | Sofía | laiko segtuką | 5.2, 7.1a', 7.2b | 1,6 s | Sofíos A (dokumentai) |
| 7 | Meistras | rodo sąskaitą $80 | 7.6 | 1,4 s | `sheet_hold` |
| 8 | Donas | tvarkosi liemenę | 0.2c, 5.2 | 1,1 s | Dono E (CEO) |
| 9 | Pam | rodo į aparatą | 5.4'' | 1,0 s | P-D6 |
| 10 | Donas | nuleidžia telefoną | 0.7b | 0,7 s | kaip Nr. 2 |
| 11 | Meistras | įrankis (stambiai) | 7.2a, 7.2a' | 0,7 s | nėra |
| 12 | Meistras | įrankis prie aparato | 7.1c | 0,6 s | kaip Nr. 11 |
| 13 | Donas | rankos ant galvos | 7.1a' | 0,5 s | nėra |

Gemini taisyklės: vienas darbo kadras vienam prašymui, rankos kadre jau nupieštos, rankos nejuda iš vietos, promptas be „first image“.

## 6. Rizikos

| Rizika | Ką darom |
|---|---|
| Dono iškarpos darytos E16 Donui; šio filmo Donas gali šiek tiek skirtis | 3 žingsnis prasideda nuo vieno kadro bandymo (7.3) |
| Pam už stalo: jos rankų 5.4 beveik nesimato, puodelis 7.8 gali uždengti veidą | puodelis prie krūtinės, ne prie veido |
| Meistras kitoje aparato pusėje: apsiverčia jo ranka su įrankiu | 7.2a intarpas apverčiamas kartu, kad ranka ateitų iš tos pačios pusės |
| Mamos nykštys pririštas prie dabartinės kameros | padėtis matuojama iš naujo, lyginam su patvirtintu kadru |
| Poza nepavyksta du kartus | stabdom, rodau variantus paveikslais |

## 7. Sprendimai (Tomas, 22 gruodžio: „trys taip“)

Visi trys: taip. 13 naujų pozų, meistras dešinėje, Dono veidai iš bibliotekos (žingsnis 3b, po gatavų rankų).

1. **Meistras dešinėje aparato pusėje?** Taip: Pam veidas laisvas. Ne: jis lieka kairėje, bet tada Pam tuose keturiuose kadruose reikia nuimti nuo stalo.
2. **Dono rankas sukam į turimas pozas?** Taip: 13 naujų pozų. Ne: paliekam tikslius filmo mostus, bet naujų pozų būtų 17.
3. **Dono veidai irgi iš tavo bibliotekos (90 veidų)?** Taip: vienas stilius su Mama, prisideda vienas žingsnis po 3-io. Ne: lieka filmo veidai.
