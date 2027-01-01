# A. Ką turime ir ko trūksta: 2–5 serijos (31 gruodžio)

**Trumpai.** Būtini **2 Gemini lapai**, abu vagies. Trečias (Cain ir tyrėjas) atsarginis: imti tik jei kodo variantas nepatiks. Visa kita yra arba piešiama kodu iš to, kas yra.

**Kaip skaityti.** ✔ yra ir atidaryta · ✎ piešiame kodu iš atidaryto (ar gerai atrodys kadre, dar **nebandyta**) · ✖ reikia Gemini · ? neatidaryta.
`S2/` = `uptimez/season-2/`, `A/` = `uptimez/` (animator, 5e729d0f) · `PH/` = `the-blueprint/rough_work/pic_hands/` (kanonas, `git -C /home/claude/uptimez show 96c1b83:…`). Kopija `/home/claude/ag/canon` senesnė: joje Cain aplanko nėra.

## Atsakymai į penkis klausimus
| Klausimas | Atsakymas |
|---|---|
| Suzan prie kavinės staliuko | ✔ iš priekio, iki juosmens, ranka ant stalo: `PH/cain_gemini/family_table_v1/suzan_alone_1..3.png` (720×915; 1 žvilgsnis į šoną). Su puodeliu ir gurkšniu: `suzan_mug.jpg`, `suzan_sip.jpg` ten pat, bet šalia sėdi Cain, reikia iškirpti. Fonas ir stalas pakeičiami kodu |
| Mr. Mustard su laikraščiu | **Nėra.** ✔ jis pats, 4 pusės ir 4 veidai: `S2/characters/npc_walkers/mustard_man/sheet_32c_picked.jpg`. ✔ laikraštis su dviem rankomis: `PH/don_gemini/library_v1/don_library_F_leisure.png`, 3 eilė, 2 langelis (sėdi Donas). Sudedame kodu |
| Cain prie savo lango | **Nėra.** ✔ rankos ant krašto ir šypsena: `S2/characters/politician/bow/04.png` (tik 309 px). ✔ stambiau, pakelta ranka su pirštu: `PH/cain_gemini/family_table_v1/cain_point.jpg` (920 px). Langą ir delną dedame kodu |
| Pam su žirklėmis | ✔ `PH/pam_gemini/library_v1/pam_library_E_office.png`, 2 eilė, 1 langelis: kerpa popierių raudonomis žirklėmis. Popierių keičiame virve. Kortelę nuimti (2 sezone kortelių nėra) |
| Pam iškišusi galvą pro langą | **Nėra.** ✔ stovi atsirėmusi abiem delnais į stalą: `pam_library_D_basic.png`, 4 eilė, 4 langelis. Stalo kraštas tampa palange, aplink ją lango rėmas: ✎ |

## Penki dalykai, kuriuos reikia žinoti prieš piešiant
1. **Langas prie Pam stalo nėra gatvės langas.** Tai Kliento kabineto stiklas (`bp_set.OFFICE_GLASS`; E07 pro jį žiūri Dadas). Jei vagis išlips pro jį, pateks į kabinetą. Gatvės langą salėje reikia nupiešti naują, kitoje sienoje: rėmas kaip `A/src/da_s8.py` `window_only` (?), už jo `A/src/bld_rooms.py` `night_city` (?).
2. **Raudona mašina yra kabrioletas, stogo ji neturi** (`S2/location-code/layers/curb/01_car.png`, atidaryta). Įlinkusio stogo nebus iš ko daryti. Pasiūlymas: ta pati mašina uždėtu kietu stogu (kodu), 3–5 serijose visur ta pati. „My Turn“ mašinos šiame repo neradau, jos nemačiau.
3. **Vakaro fasadas turi 5 aukštus, ne 6** (`A/series/building-gemini-bigshot-low-v1.png`: šviečiantis viršus, 3 eilės, parteris). Kavinės lange (`06_Cafe_base.png`) aukštai 6. Kanonas: visur 6. Taisymas: nukopijuoti vieną langų eilę. Tas pats fasadas jau yra 1 serijos 8 kadre, taisyti abu kartu.
4. **Dono paltas uždengtų baltą kostiumą**, o 3 serijoje baltą kostiumą turime matyti. Be to, 2 sezono Dono palto neradau: jis visur su liemene. Pasiūlymas: paltas kabo vagiui ant dilbio ir peties kaip ant kabyklos, atskiras kodo sluoksnis. Spalva: Tomo žodis.
5. **1 serijoje vagies rankos jau nupieštos**: oda (205,157,125), balta rankovė (243,240,232), juodas marškinių kraštelis. Naujas vagis turi sutapti; spalvos įrašytos į užklausas.

## 2 serija, ZERO CUSTOMERS
| Kadras | Kas matosi | Būsena ir kelias |
|---|---|---|
| 2.1 vagis įeina, „I'm a customer.“ | vagis iš priekio, virvė ant peties | ✖ 1 lapas |
| | salė be žmonių, vakaras | ✔ salė: `S2/split/set_s2_hall_sheet_v1.png`, kodas `split_s2_v1.py` D. Ji dieninė; vakarą ✎ |
| 2.2 Donas kabina paltą | Donas, ištiesta ranka | ✔ `PH/don_gemini/library_v1/don_library_D_basic.png`, 2 eilė, 4 langelis; veidas iš `PH/don_gemini/library_v2/faces/cut/` ? |
| | paltas | ✎ naujas daiktas, pirma daikto lapas Tomui |
| 2.3 raktai į delną | vagies delnas | ✖ 2 lapas, 1 poza |
| | Dono ranka su raktais | ✎ `PH/daddys_home_gemini/library_v2/don_give_L.png` ✔ + raktai. Rankos su raktais pavyzdys: Dado `father_library_A_business.png`, 4 eilė, 1 langelis ✔ |
| 2.4 robotas atsiremia, „Zero results.“ | robotas, ištiesta ranka | ✔ `PH/robot_gemini/library_v1/robot_library_D_basic.png`, 2 eilė, 4 langelis; pasvirimas ✎. Kortelę HR nuimti |
| | ekrano užrašas | `S2/episodes/running-gags/robot_screen.py`, `0 RESULTS` (kodą skaičiau, vaizdo ?) |
| 2.5 Donas nusisuka: „Shh.“ | Donas iš nugaros, pakyla pirštas | ✔ `PH/don_gemini/library_v2/back/don_back_0..4.png` (lapą mačiau; iki juosmens) |
| 2.6 Pam prie aparato, vagis riša virvę | Pam iš nugaros | ✔ `PH/pam_gemini/library_v2/pam_library_T_turn.png`, 2 eilė, 1 langelis |
| | kavos aparatas | ✔ kanone `the-blueprint/rough_work/gags/library_v1/machine_pop/first.png`, bet su lapeliu OUT OF ORDER: lapelį nuimti ✎ |
| | Pam stalas | ✔ `S2/episodes/07-the-counter/gemini/2_hands_start.png`, piešia `e07_start_hands.py`. Puodelis garstyčių spalvos |
| | vagis klūpo ir riša | ✖ 2 lapas, 2 poza |
| 2.7 lipa pro langą | vagis, koja per palangę | ✖ 2 lapas, 3 poza |
| | gatvės langas salėje | ✎ (žr. 1 punktą) |
| 2.8 kavinė, Suzan pakelia akis | Suzan iš priekio | ✔ `suzan_alone_1.png`; akys aukštyn ✎ |
| | tyrėjas iš nugaros su laikraščiu | ✎ `sheet_32c_picked.jpg`, 4 figūra (nugara) + laikraščio kraštai iš Dono lapo |
| | kavinės vidus, **kamera nuo lango į vidų** | ✎ siena, lempos ir stalas iš `S2/location-pack/art/06_Cafe_base.png` ✔. Toks kampas vienintelis tinka: ji žiūri į langą, jis sėdi nugara į jį |

## 3 serija, NOTHING HAPPENS HERE
| Kadras | Kas matosi | Būsena ir kelias |
|---|---|---|
| 3.1 „Live from the safest street in town!“ | Ruby su mikrofonu | ✔ `S2/characters/ruby_library/ruby_R01.png` (mikrofonas prie burnos), R05 (pirštas). Iškirpta: `S2/episodes/inserts/word-of-mouth/wom_02_ruby.py` `place` (kodas). Figūra iki blauzdų |
| | visa figūra | ✔ `S2/ruby-tv/06-debate/take/tug_01.png`, bet ranka prie krepšio |
| | gatvė, įėjimas | ✔ `A/series/building-gemini-entrance-v1.png` (vakaras; virš durų tik 2 aukšto langai) |
| | fasadas virš galvos | ✔ `building-gemini-bigshot-low-v1.png` + trys langai ✎. Mėlyną mašiną kairėje uždengti raudona |
| | vagis ant virvės, iš nugaros | ✖ 2 lapas, 4 poza |
| 3.2 „Behind you!“ | operatorius iš nugaros su kamera | ✔ `S2/episodes/03-the-terrace/set_gemini/1_pour/A_wide_cameraman.jpg`, apačia kairėje. Iškirpti, ekranėlį pakeisti ✎. Veido nėra ir nereikia |
| 3.3 priartinimas į Cain langą | kambarys | ✔ `S2/location-pack/politician-flat/gemini/42a_flat_4.jpg`; lango rėmas aplink ✎, rėmą su portretu palikti už kadro |
| | Cain moja | ✎ `cain_point.jpg` ranka, o delnas iš `S2/ruby-tv/04-door/gemini/guard_palm_take.jpg` ✔ (2048 px, atviras delnas). Jei negerai: 3 lapas |
| | krepšys su YES ant stalo | ✔ `PH/cain_gemini/debate_v1/bag_yes_closed.png` |
| | balta ranka ima krepšį | ✎ iš 1 serijos rankos (`ep1/we_closed_stills_v1.py` `pickhand`, laiko rašiklį: pirštus tikrinti) arba ranka iš 2 lapo, 5 poza |
| 3.4 Ruby: „On me.“ | Ruby pasilenkia į kadrą | ✔ `ruby_R20.png` (delnas) arba `ruby_R08.png` (ranka ant klubo); pasvirimas ✎ |
| 3.5 vagis jau su krepšiu | kabo viena ranka | ✖ 2 lapas, 5 poza |
| 3.6 Klientas uždengia langą televizoriuje | kabinetas su TV | ✔ `S2/episodes/inserts/follow-the-money/office/office_v1_cain_tv_clean.png` |
| | jo ranka iš nugaros | ✎ `PH/client_gemini/library_v1/client_library_D_basic.png`, 4 eilė, 4 langelis (plaštaka iš viršaus). Kabinete jis baltais marškinėliais, ne žaliu švarku. Pirmas kandidatas išmesti |
| 3.7 „Everything's fine!“ | Cain prie lango, sutrikusi šypsena | ✔ `bow/04.png` (309 px: mažam langui užtenka, stambiam ne); stambiai `debate_v1/hug_wig_on.png` ✔ (dantys sukąsti, 1449 px), rankas dengia palangė |
| | perukas piestu | ✔ `debate_v1/wig_front.png` + plikas `hug_bald.png`; šuolį daro kodas ✎ |

## 4 serija, ONE SIP
| Kadras | Kas matosi | Būsena ir kelias |
|---|---|---|
| 4.1 stalas trūkteli, kava pro šalį | Pam su puodeliu | ✔ `pam_library_D_basic.png`, 4 eilė, 2 langelis (puodelis baltas, perdažyti garstyčių) |
| | stalas slenka, kavos lankas | ✎ iš E07 stalo |
| 4.2 „Who tied this here?“ žirklės | Pam su žirklėmis | ✔ `pam_library_E_office.png`, 2 eilė, 1 langelis; vietoj popieriaus virvė ✎ |
| 4.3 virvė atšoka, stalas sustoja prie lango | langas, virvė | ✎ |
| 4.4 vagis krenta pro Vale langą | vagis krenta | ✖ 2 lapas, 6 poza |
| | Vale studija | ✔ `S2/location-pack/vale/gemini/30b_podcast_two.jpg`; skylė lubose ir pakrypęs užrašas ✎ |
| | Vale iš nugaros | nugaros **nėra** (atidaryti `new_faces_library/bodies_v2/vale_*.jpg`: visi iš priekio). ✎ maža figūra: juodi plaukai, juodas švarkas, turkio šalikas. Apie 1 s, užtenka |
| 4.5 nukrenta ant raudonos mašinos už Ruby | vagis guli ant stogo | ✖ 2 lapas, 7 poza |
| | mašina sveika ir įlinkusi | ✎ (žr. 2 punktą), dvi būsenos, pirma daikto lapas |
| 4.6 „Oh no. A customer.“ | Pam lange, žiūri žemyn | ✎ `pam_library_D_basic.png`, 4 eilė, 4 langelis; akis žemyn, rėmas |
| | tuščias puodelis | ✎ iš E07 puodelio |
| 4.7 „Finally. Somebody sees me.“ | vagies veidas stambiai | ✖ 1 lapas, apatinė eilė; kameros rėmelis ir LIVE ✎ |
| 4.8 tyrėjas nuleidžia laikraštį, „Whose is this?“ | iš nugaros kavinėje | ✎ kaip 2.8, laikraštis žemyn |
| | ateina gatvėje | ✔ `sheet_32c_picked.jpg`, 2 figūra (be telefono), įslenka į kadrą. `mustard_man/walk_R_*` netinka: rankoje telefonas |

## 5 serija, NOT MINE
| Kadras | Kas matosi | Būsena ir kelias |
|---|---|---|
| 5.1 abu: „Not mine!“ | vagis iš priekio | ✖ 1 lapas (susivėlę plaukai: 2 lapas, 8 poza) |
| | Cain su krepšiu | ✔ `debate_v1/hug_wig_on.png`: apkabinęs krepšį abiem rankomis. „Ne mano“ apsikabinus krepšį juokingiau už ranką ant rankenos (pasiūlymas). Ranka ant rankenos iš priekio: 3 lapas |
| | Ruby laiko mikrofoną jiems | ✔ `ruby_R02.png` (ranka ištiesta) |
| | naktis, įlinkusi mašina | ✔ `building-gemini-entrance-v1.png`, mašina iš 4 serijos |
| 5.2 perukas krenta į krepšį | plikas Cain, perukas | ✔ `hug_bald.png`, `hug_bald_smile_up.png`, `wig_front.png` |
| | praviras krepšys | ✔ `/home/claude/S2 krepsys rekvizitas v3.png`, kodas `S2/props/bag_sheet_v3.py` `bag(state="open")` |
| 5.3 „And this?“ | tyrėjas pakelia peruką | ✎ `sheet_32c_picked.jpg` + pirštai iš `S2/ruby-tv/03-dad/gemini/dad_lay_note_take.jpg` ✔ su garstyčių rankove. Jei negerai: 3 lapas |
| 5.4 YES nusilupa, liūtas | krepšys stambiai | ✔ `S2/episodes/inserts/next-table/art/bag_closed.png` (liūtas) ir `S2/ruby-tv/06-debate/art/bag_jammed.png` (YES): ta pati forma, lipdukas gula tiksliai |
| 5.5 vagis ištiesia rankas | riešai kartu | ✖ 2 lapas, 8 poza |
| | antrankiai | ✔ pavyzdys `don_library_G2_costumes.png`, 2 eilė, 1 langelis; piešti ✎ mažus |
| 5.6 Donas žiūri į stogą, atsiima paltą | liūdnas Donas | ✔ `S2/split/gemini/e01_don_sad_gemini_v1.png` (kabinete, su kortele: iškirpti) |
| 5.7 Dadas nustoja skaičiuoti, „My money.“ | klubas su TV | ✔ `S2/episodes/inserts/follow-the-money/club/club_plate_nofather.png` (šalia sargybinis; TV yra) |
| | Dadas skaičiuoja | ✔ `PH/father_gemini/money_count_v1/cells/count_01.png` (mačiau 01; 02–16 ?) |
| 5.8 kumštis uždengia ekraną | kumštis per visą kadrą | ✎ `PH/daddys_home_gemini/library_v2/don_clench_L.png` ✔ (dvi spalvos, galima didinti) + Dado žiedas ir bordo rankovė. Didelis Dado kumštis be ginklo neegzistuoja |

## Gemini lapai (taupiai)
| Lapas | Kas jame | Ką atrakina |
|---|---|---|
| **1. Vagis, kas jis** (būtinas) | 4 pusės ir 4 veidai | 2.1, 4.7, 5.1 ir pavyzdys antram lapui |
| **2. Vagis, ką daro** (būtinas) | 8 pozos | 2.3, 2.6, 2.7, 3.1, 3.3, 3.5, 4.4, 4.5, 5.1, 5.5 |
| 3. Cain ir tyrėjas (atsarga) | 3 + 3 pozos | 3.3, 5.1, 5.3, 2.8, 4.8, tik jei kodo kadras Tomui netiks |

Eilė: 1 lapas → Tomas renkasi → 2 lapas su pasirinktu 1 lapu. Krepšio, palto ir mašinos lapuose nėra: krepšys žalias kaip fonas, juos dedame kodu. Pavyzdžiai paruošti: `/dev/shm/heist/A/ref/` (laikina vieta, prieš siunčiant nukopijuoti).

### 1 lapas. Pridėti `ref_style_mustard.jpg` (tai `sheet_32c_picked.jpg`)
```
Create one 16:9 character sheet of ONE new cartoon man, in exactly the same flat 2D drawing style, line weight and head-to-body proportions as the attached sheet of the man in the mustard jacket. Do not draw the man in the mustard jacket. Flat solid bright green background (#00B140), nothing else on it.
The new man: about 40, tall and thin, long narrow face, long straight nose, dark neat hair combed back, clean shaven, light tan skin (#CD9D7D), calm and very polite. White two-piece suit (#F3F0E8), black shirt buttoned with no tie, a thin line of black shirt cuff showing at each wrist, black shoes. A coil of tan rope hangs on his right shoulder.
Top row, four whole figures from head to shoes, same height, standing on the same line, arms hanging relaxed: front view, three-quarter view, side view, back view. The rope stays on his right shoulder in every view.
Bottom row, four head-and-shoulders portraits, large, facing us, no rope: 1 calm with mouth closed; 2 small polite smile; 3 surprised, eyes wide, mouth a little open; 4 touched and relieved, eyebrows raised in the middle, small smile.
Thick dark outlines, flat colours, no shading, no gradients, no shadows, no ground line. Every hand has four fingers and a thumb. Leave clear green space between all drawings.
No hat, no sunglasses, no flower, no jewellery, no weapon, no bag, no text, no labels, no frames.
```

### 2 lapas. Pridėti Tomo pasirinktą 1 lapą
```
Create one 16:9 pose sheet of the man in the attached character sheet. Keep exactly the same man: the same face, hair, tan skin, white suit, black shirt, black cuffs, black shoes, the same thickness of line. Flat solid bright green background (#00B140), nothing else on it.
Eight whole figures from head to shoes, two rows of four, all at the same scale, with clear green space between them:
1. Front view, standing, coil of tan rope on his right shoulder, his left hand held out in front at waist height, palm up and empty, polite smile.
2. Side view facing right, kneeling on one knee, both hands close together in front of him pulling a short piece of tan rope into a knot.
3. Three-quarter back view, climbing: one leg raised high and bent as if going over a window sill, the other foot on the floor, both hands at waist height resting on a sill that is not drawn.
4. Back view, hanging on one straight vertical tan rope, both hands on the rope above his head, legs crossed around the rope, body straight.
5. Back view, hanging on one straight vertical tan rope by his right hand, his left arm stretched out to the side with a closed fist, as if holding the handle of a bag that is not drawn.
6. Falling, seen from the front, back downwards, arms and legs up in the air, mouth open, eyes wide.
7. Lying flat on his back, seen from the side, knees bent over an edge that is not drawn, head turned to us, calm face, messy hair.
8. Front view, standing, messy hair, both arms held out in front of him, wrists together, fists closed, small polite smile.
Rope only in figures 1, 2, 4 and 5. Thick dark outlines, flat colours, no shading, no gradients, no shadows, no ground line. Every arm joins its shoulder and bends only at the elbow; every open hand has four fingers and a thumb.
No window, no furniture, no car, no bag, no handcuffs, no hat, no text, no numbers, no labels, no frames.
```

### 3 lapas, atsarga. Pridėti `ref_cain.jpg` ir `ref_style_mustard.jpg` (daugiau nei 2 paveikslų Gemini nepriima)
```
Create one 16:9 pose sheet with two cartoon men, both exactly as in the attached sheets: the politician with the tall white hair and the suit that is half blue and half red, and the quiet man in the mustard jacket and flat cap. Same faces, same clothes, same thickness of line. Flat solid bright green background (#00B140), nothing else on it.
Six whole figures from head to shoes in one row, both men at the same scale, clear green space between them:
1. The politician, front view, big smile, right hand raised high and waving with an open palm, left arm hanging.
2. The politician, front view, big nervous smile showing teeth, left arm straight down with a closed fist, as if gripping the handle of a bag that is not drawn, right arm hanging.
3. The same as figure 2, but he is completely bald and does not know it.
4. The man in the mustard jacket, sitting on a plain dark brown chair, front view, holding an open newspaper with both hands, only his eyes and cap above it. The newspaper has grey lines instead of words.
5. The man in the mustard jacket, standing, front view, his right hand raised to chest height, thumb and first finger pinched together as if holding up a small thing that is not drawn, one eyebrow raised.
6. The man in the mustard jacket, standing, three-quarter view, a small pair of metal handcuffs hanging from the first finger of his right hand.
Thick dark outlines, flat colours, no shading, no gradients, no shadows, no ground line. Every open hand has four fingers and a thumb.
No bag, no wig on its own, no flags, no text, no labels, no frames.
```

## Ko netikrinau
Dono veidų kirpiniai, `robot_screen.py` vaizdas, `da_s8.window_only`, `bld_rooms.night_city`, Dado skaičiavimo 02–16, balsai ir garsai. Nė vienas ✎ kadras dar nesudėtas: pirmi bandyti Cain mojimą, tyrėją su laikraščiu ir mašinos stogą, nes nuo jų priklauso, ar reikės 3 lapo.
