# The Double Agent: rankos nuo nulio pagal kanoną (nuo 2026-12-28)

Tomas, 28 Dec: „nuimi visas senas rankas, nei vienos senos rankos“, „viską iš naujo, nuo nulio, pagal kanoną“ (DITreneris/uptimez), „kiekvienam herojui pereiname po vieną ranką“.

**Kas atmesta.** Pirmas bandymas (iškirptos plaštakos, priklijuotos prie seno riešo, `da_gem_cut.py`, `gem_hands/`): Tomas atmetė visą. Priežastis: riešas buvo pieštas kodu, kumštis išgalvotas, „PAVYKO“ rašyta iš mažų iškarpų.

**Kaip dirbama.**
1. Visos senos rankos nuimtos (`da_gem_hands.BARE`). Tuščia rankovė = ranka dar nepadaryta.
2. Plaštaka su rankogaliu iš kanono langelio, rankovė tokio pat pločio ir kontūro kaip lape, vienu kontūru nuo peties (`da_canon_arms.py`). Kabanti ranka visa iš langelio. Daiktas, kurį ranka liečia, imamas kartu.
3. Herojus rodomas tik tada, kai turi visas rankas visuose kadruose (Tomas, 28 Dec: „ar jam nereikia rankų kažkokiuose kadruose?“).
4. Ranka imama tik iš to langelio, kuris skirtas TAM darbui. Jei poza netinka kadrui, keičiama poza, ne ranka. Tomui rodoma šalia kanono langelio, su jo numeriu.
5. Kiekviena ranka tikrinama visa: petys, alkūnė, riešas, plaštaka, daiktas. Alkūnė niekada nelenda į kūną; jei lenda, keičiama vieta ar poza. Tikrina `da_canon_arms.check_elbows()` (mato nupieštas rankas) ir akys dideliame kadre. Judesio kadrai žiūrimi kas antras: daiktas visą laiką rankoje.
6. Kol herojus kalba, piešiama tik viena burna (`da_gem_hands.one_mouth`).
7. Papuošalas ir daiktas turi būti tas pats visuose kadruose: ta pati ranka, tas pats pirštas, tas pats piešinys. Tikrinama padėjus visus kadrus greta.
8. Skirtingi daiktai laikomi skirtingai: lapas už kraštų, sunkus daiktas iš apačios, rankose matosi svoris (Tomas, 29 Dec).
9. GEMINI NIEKADA NEDUODAMA FIGŪROS BE RANKŲ (Tomas, 20 ir 29 Dec): vienas kadras, jame jos kanono rankos jau nupieštos.
10. Du nepavykę bandymai toje pačioje vietoje = stop ir variantai.

**Būsenos:** LAUKIA · RODOMA (laukia Tomo) · TINKA (Tomas patvirtino) · NEPAVYKO (kodėl).

| Herojus | Ranka | Kur | Kanono šaltinis | Būsena |
|---|---|---|---|---|
| visi | senos rankos nuimtos | 15a, 15b | – | TINKA (29 Dec) (roboto žnyplės lieka: tai jo kanonas) |
| Donas | 1. kabanti | visur, kur nieko nedaro | D1 | TINKA (29 Dec); buvo RODOMA (28 Dec, 2 kartas) |
| Donas | 2. ant sosto ranktūrio | 15a 0:00–0:04; 15b 0:00, 0:35, 0:42 | D15 | TINKA (29 Dec); buvo RODOMA (3 kartas); 2 kartas NEPAVYKO: alkūnė kūne. Donas pastatytas 34 vnt. toliau nuo sosto |
| Donas | 3. rodo | 15b 0:01–0:03 | D6 | TINKA (29 Dec); buvo RODOMA (28 Dec, 2 kartas) |
| Donas | 4. delnas; abu delnai aukštyn | 15a 0:04, 0:05, 0:24; 15b 0:25–0:27, 0:32–0:35 | D8; D10 | TINKA (29 Dec); buvo RODOMA (3 kartas); 2 kartas NEPAVYKO: 15b 0:25 alkūnė kūne |
| Donas | 5a. puodelis už ąsos (ranka, ąsa ir puodelis vienu gabalu) | 15a 0:18 stambiai, 0:23, 0:29, 0:40–0:43 | D14 | TINKA (29 Dec); buvo RODOMA (28 Dec, 3 kartas); 2 kartas NEPAVYKO: buvo D15, durų strypo kumštis |
| Donas | 5b. paduoda dovaną už ąsos | 15a 0:17–0:19 | Pam ir Dono lapas H12 | TINKA (29 Dec); buvo RODOMA (3 kartas) |
| Donas | 5c. lėkštutė ant delno | 15a 0:34–0:43 | D8 | TINKA (29 Dec); buvo RODOMA |
| Donas | 6. lapas, keturi pirštai priekyje | 15b 0:21–0:24 | Pam ir Dono lapas H2 | TINKA (29 Dec); buvo RODOMA (4 kartas); 3 kartas NEPAVYKO: 15b 0:22 lapas atsiskyrė nuo rankos; 2 kartas: buvo D15 |
| Donas | 7. pirštas: žvaigždė, skylė, karūna; plaukas | 15b 0:15, 0:22; 15a 0:36–0:38 | D13, D11; D10 | TINKA (29 Dec); buvo RODOMA (28 Dec, 2 kartas) |
| Donas | dvi lūpos kalbant | 15a 0:18–0:19, 0:37; 15b 0:15, 0:25–0:26 | – | TINKA (29 Dec); buvo RODOMA; buvo NEPAVYKO: šypsena piešta ant kalbančios burnos |
| Pam | 1. kabo | visur, kur nieko nedaro | D1 | TINKA (28 Dec) |
| Pam | 2. puodelis už ąsos (mėlynas, dovana, PAM), ranka, ąsa ir puodelis vienu gabalu | 15a 0:17–0:23, 0:26–0:27; 15b 0:30–0:42 | D14 | TINKA (28 Dec) |
| Pam | 3. kavinukas už ąsos | 15a 0:24–0:26 | H10 poza, D14 plaštaka be puodelio | TINKA (29 Dec), pakeista: kavinuką laiko artimesnė ranka, nebe per krūtinę |
| Pam | 4. atviras delnas; lėkštutė ant delno | 15a 0:19, 0:26–0:29, 0:33–0:34; 15b 0:29 | D8 | TINKA (29 Dec), pakeista (pakeista 15a 0:19) |
| Pam | 5. lapas ir planas, keturi pirštai priekyje | 15b 0:10–0:15, 0:24–0:42 | H1 (D16 plano nelaiko, todėl nenaudotas) | TINKA (29 Dec), pakeista (15b 0:12, 0:14, 0:24–0:27: lapas toliau nuo kūno, alkūnė nebe kūne) |
| Pam | 6. pirštas ant žvaigždės | 15b 0:20, 0:25–0:26 | S63 | TINKA (28 Dec) |
| Pam | 7. durų kraštas | 15a 0:39–0:40 | D15 | TINKA (28 Dec) |
| Tėvas | 1. rankos sudėtos, sėdi | 15a 0:15–0:17; 15b 0:27–0:31, 0:35–0:42 | D2 (abi rankos vienu gabalu) | TINKA (29 Dec) |
| Tėvas | 2. pirštu parverčia Dono nuotrauką | 15a 0:15–0:16 | D7 | TINKA (29 Dec) |
| Tėvas | 3. kabo, eina pro kamerą | 15a 0:05–0:07 | D1 | TINKA (29 Dec); anksčiau rankų ten visai nebuvo |
| Tėvas | 4. kabina kortelę, laiko už krašto; paleidžia | 15a 0:07 | A1; B6 | TINKA (29 Dec) |
| Tėvas | 5. laiko puodelį už korpuso; tuščias delnas | 15b 0:29–0:30 | A8 (kanone laiko telefoną: langelio su puodeliu už korpuso nėra); B3 | TINKA (29 Dec) |
| Tėvas | vienas žiedas: visur kairės rankos bevardis pirštas, vienodai nupieštas (auksinis rėmas, raudonas akmuo) | visur | D2, D1, A1, A8, B6, B3 lapuose žiedas ant skirtingų pirštų ir skirtingai pieštas; pas mus suvienodintas (`da_canon_father.RING`) | TINKA (29 Dec); 1 kartas NEPAVYKO: ant plaštakos; 2 kartas NEPAVYKO: ant skirtingų pirštų |
| Klientas | 1. atviras delnas, paima puodelį už ąsos | 15a 0:27–0:28 | D8, D14 | TINKA (29 Dec) |
| Klientas | 2. pirštas į 7 garažą | 15b 0:27–0:28 | D7 | TINKA (29 Dec) |
| Klientas | 3. rankos ant stalo ir ant ritinio | 15b 0:18, 0:27–0:41 | D16 | TINKA (29 Dec) |
| Mama | rankos ant klubų | 15a 0:29–0:33; 15b 0:06–0:10 | E5 (plaštaka: `daddys_home_gemini/library_v2/mom_hip.png`) | TINKA (29 Dec) |
| Mama | mezginys ant stalo nebejuda pats | 15a 0:39–0:40 | – | TINKA (29 Dec); jos rankos sudėtos, už stalo nesimato |
| Sofía | 1. dėžutė su sąvaržėlėmis ant abiejų delnų, pirštai iš apačios į priekį, nykštys prie šono | 15a 0:08–0:09 | Tomo Gemini piešinys ant mūsų kadro (3 iš 3), `canon_arms/sofia_box_gemini.jpg`; dėžutė `da_clipbox.py` (32 sąvaržėlės, ištuštėja nuo viršaus) | TINKA (29 Dec); 2 kartas NEPAVYKO: be svorio, ant nykščio ir riešo; 1 kartas NEPAVYKO: laikė kaip lapą |
| Sofía | 2. lapas abiem rankomis | 15a 0:15–0:17; 15b 0:28–0:31, 0:37–0:41 | A lapas, langelis 10 | TINKA (29 Dec) |

Pakeista kartu su Dono rankomis: 15a pabaigoje lėkštutė nuo pirmo kadro jam prie šono (rankos nebesikryžiuoja); 15b 0:14 žvaigždės juostelė imama iš dešinio šono, ne per kūną.

Pakeista kartu su Pam rankomis: 15a 0:18 ji stovi arčiau Dono, dovaną ima ta pačia ranka, iš kurios iškrito mėlynas puodelis (kaip H10–H12); 15a 0:27 geltoną puodelį laiko prie krūtinės (kanone nėra rankos, ištiesiančios puodelį į išorę), todėl Kliento ranka turi siekti toliau; 15a 0:34 ji sustoja per rankos atstumą nuo Dono, jo delnas paima lėkštutę iš apačios, ji nebekaba ore.

Kaip kviesti: `da_canon_arms.want(k, side, cell, at=...)` Pam, `DON_AT` Donui, `big()` įstarpiniams, `da_canon_father` Tėvui (`arm`, `walk`, `reach`), `da_canon_mom` Mamai, `da_canon_sofia` Sofíai.

**Visų herojų rankos TINKA (Tomas, 29 Dec 08:35).**

## Dar atvira prieš v9

- Balsai `d1`, `d2` atkurti 29 Dec tuo pačiu receptu (`da_split_voices.py`, Kokoro; kontrolinės c1, b4, c3 sutapo 100 %), jie `da_voices/takes`. v21 garsas surinktas iš scenų `mix()` (`v21_audio_rebuild.py` → `/tmp/v21.f32`), nes paties v21 failo saugykloje nėra.
**Pilna patikra be renderio (Tomas, 29 Dec 08:40: „patikras visas paleidžiam“).** Nupiešti visi kadrai: 15a 1313, 15b 1277.

| Patikra | 15a | 15b |
|---|---|---|
| Kadrai nupiešti iki galo | OK | OK |
| Senieji rankų vartai | 441 pranešimas, 8 vietos | 12 pranešimų, 3 vietos |
| Tos vietos akimis iš arti | rankos geros | rankos geros |
| Burbulai (30) | 0 klaidų | 0 klaidų |
| Lūpos kalbant | OK | Mama 0:08 ir Klientas 0:28 kalbėjo užčiaupta burna: pataisyta (`mom_fs.TALK_GLARE`, `da_split.s73_surface`) |
| Balsai | burbulas L13 ieškojo nesamo 3.4_B, filme skamba 3.4_A: pataisyta | OK |
| Kūnai stovi apie 1 s | 0:25,0 | 0:02,5; 0:04,7; 0:07,2; 0:08,5; 0:23,5 |

- Senieji rankų vartai (THUMB, VESSEL, POLE, STRAIGHT) skaito kodo rankas, kurių ekrane nebėra. Nuo 29 Dec jie kanono režime išjungti, vietoj jų nupieštas alkūnes tikrina `da_canon_arms.check_elbows()` (`da_split._painted`); kitos taisyklės liko.
- v9 paleistas 29 Dec (Tomas: „Tvarkyk“).

- Sofía visame filme tuo pačiu pilku kostiumėliu (Tomas, 29 Dec: „turi būti filme vienodas“): už stiklo pakeista (`da_set._sofia_in`).

## Ankstesnio bandymo klaidos, kurių nekartoti

- Pam: alkūnė ar dilbis ant krūtinės (15b 0:14, 0:24, 0:27; 15a 0:19), puodelio ąsos niekas nelaiko (15a 0:18, 0:23).
- Donas: nykštys ne toje pusėje prie puodelio (15a 0:29, 0:41), plaštaka auga iš galvos (15a 0:36, 0:37), ant žvaigždės nėra pirštų (15b 0:15), skylėje kumštis vietoj piršto (15b 0:22).
- Tėvas: rodo be piršto (15a 0:16), kortelės nelaiko (15a 0:07). Klientas: uždengia PAM (15a 0:28), lūžęs dilbis (15b 0:27). Mama: rankos ant pilvo, ne ant klubų.
