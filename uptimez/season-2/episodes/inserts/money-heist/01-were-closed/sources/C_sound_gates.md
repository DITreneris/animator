# C. Balsai, garsas, judesys, vartai, darbų eilė (5 serijos)

Šaltiniai: `konceptas.md`; animator repo, commit `5e729d0f` (tik skaityta). `S2/` = `uptimez/season-2/`, `A/` = `uptimez/`.
Nieko negeneruota, nerenderinta, neklausyta. **[N]** = neatidaryta / nepatikrinta.

## 0. Radiniai, kurie keičia planą
1. **Dad klipas: spragtelėjimas yra už naudojamo gabalo.** Ginklas pakyla ~5,6–6,0 s, gaiduką nykštys atlaužia ~7,8 s. Gabalas 4,75–7,4 to nerodo.
   Nuo ~8,0 s Dad lūpos linksta į šypseną, o Dad nesišypso. Siūlau **~5,2–7,9 s**; ribą patikrinti po kadrą.
2. Klipas 1280×720, 24 k/s, žalias fonas, plaukų viršus nukirptas. 1080×1920 kadre jis bus didinamas, o standartas sako „be didinimo“: sutarti kaip išimtį.
   Klipo garso neimti: nuo ~5,5 s kyla nuolatinis fonas. Imame tik vaizdą.
3. **`animation_check.py` pats daro `git fetch` ir ima vartus iš `origin/main`.** Vietinis `origin/main` (`1628d75c`) senesnis už `5e729d0f`, jo `motion_gate` neturi M5 (lingavimo).
   Kol negalima fetch: `--no-repo-gates`, o vartus leisti atskirai iš `5e729d0f` (komandos 4 sk.).
4. **1 serijos juodraštiniai kadrai** (`ep1/Were_Closed_kadrai_v1.png`): 5 kadro burbulo „...Are you open?“ apačia ~y 1487, riba 1440. Burbulą pakelti. Matuota iš lapo, apytiksliai.
5. Kode čia yra tik `kokoro-v1.0.int8.onnx`. Dalis naujų skriptų ieško `/tmp/kkm/kokoro-v1.0.onnx`: to failo nėra, kelią reikės pataisyti.

## 1. Balsai
Visi Kokoro, sausi (be aido). Efektas tik robotui. Pirma klausti `S2/voice-bank/voice_bank.py`, tada paskutinio filmo įrašų.

| Kas | Balsas ir nustatymai | Failas ir eilutė | Paskutinis filmas |
|---|---|---|---|
| Dad | B: `am_onyx` + 45 % `bm_george`, greitis 0.84, −3 pustoniai | `A/src/dh_voices.py:27,37,40`; kviečia `S2/ruby-tv/07-mom-leaving/voices.py:11` | *Mom Is Leaving* (30 Dec) |
| Don | `am_onyx`, en-us, 0.88–1.0 pagal eilutę | `S2/episodes/04-first-contract/e04_voices_v2.py:6,16` | E04 (31 Dec) |
| Pam | A: `bf_emma`, en-gb, 0.92 | `A/src/sound_xmas.py:13,40`; `S2/episodes/01-breaking/e01_voices.py:34,60` | S2: E01; vėlesnės filmo eilutės 2 sezone neradau |
| Robotas | B: `am_echo`, greitis 1.12, +2 pustoniai, ring 0.20, comb 0.45 | `A/src/sound_iwry.py:22`; `A/src/sound_bc.py:68`; `S2/episodes/07-the-counter/e07_voices.py:12` | E07 |
| Ruby | C: `af_sarah`, en-us, 1.05 (trumpai .85–.9) | `S2/ruby-tv/ruby_tv_voices.py:42,169`; `S2/ruby-tv/07-mom-leaving/voices.py:10` | *Mom Is Leaving* |
| Cain | `am_michael`, en-us, .82–1.0, gyvesnė melodija | `S2/episodes/inserts/word-of-mouth/wom_04_voices.py:3,5` | *The Official Photo* |

Balso neturi trys. Kandidatai yra modelio faile; `em_alex` ir `pm_alex` repo dar nenaudoti.

| Kas | A | B | Kodėl |
|---|---|---|---|
| Vagis | `em_alex`, en-us, 0.95: mandagus, su akcentu | `bm_daniel`, en-gb, 0.95: labai mandagus, be užuominos | **Ne `im_nicola`**: tai Benny. Akcentas gali per anksti išduoti mafiją, todėl spręsti Tomui |
| Operatorius | `am_liam`, en-us, 1.08: jaunas, skubus | `pm_alex`, en-us, 1.05 | Ne `am_puck` (Otto), ne `am_eric` (Jay) |
| Detektyvas | `bm_lewis`, en-gb, 0.88: žemas, pavargęs | `am_adam`, en-us, 0.90, −1 pustonis | `am_adam` −1 jau yra kavos meistras (*Daddy's Home*), todėl A saugesnis |

- 5 serijoje vagis ir Cain sako kartu „Not mine!“. Kiekvieną įrašą tikrinti atskirai, paskui kartu. Balsai turi aiškiai skirtis, kitaip girdisi vienas.
- Vieno žodžio eilutės („No.“, „Not mine!“) per greitos (Tomo taisyklė, iš atminties `preferences.md`): palikti pauzę prieš ir po.
- 1 serijoje vagies burnos nematome: jo eilutei reikia aiškios burbulo uodegos į žiūrovo pusę. Taisyklė L266 prašo abiejų kalbančiųjų kadre: rankos čia atstoja jį, tai sutarti.

## 2. Garsas
Visi keliai repo patikrinti; kaip skamba, neklausyta.

| Reikia | Turime | Trūksta / ar gali kodas |
|---|---|---|
| Spynos krapštymas | dalys: `metal_click` `A/src/sound_on.py:274`; `tick` `A/payday/src/garsas.py:27`; `ratchet` `A/src/sound_bc_mix5.py:125` | paties nėra. Kodas gali: 6–8 nelygūs spragtelėjimai, pabaigoje žemesnis „klak“ |
| Durys | Tomo įrašai `A/coming-to-the-meeting/sfx_tomas/rec97.wav` (rankena 1.25–1.85, sąvara 1.80–2.60, trenksmas 4.30–5.90); rec95 atidaro ir uždaro tyliai. Imti per `take()`, `A/src/ctm_sound.py:206` | užtenka. Sintetinių durų neimti: Tomas jas jau keitė įrašu |
| Ginklo gaidukas | `gun_click()` `A/src/sound_on.py:280`: du sausi spragtelėjimai | užtenka. Šūvio nėra ir nereikia |
| Virvės girgždesys | `creak(d)` `A/src/ps_blind_sfx.py:78` (virvė laiko svorį); `creak` `A/payday/src/garsas.py:38` | užtenka |
| Virvės atšokimas, kirpimas | `twang` `A/src/sound_xmas.py:157`; `cik` (žirklės) `S2/dj-jay/02-bug-in-my-sobriety/film/garsas2.py:7` | užtenka |
| Stalo braukimas | `scrape` `A/src/of_sound.py:94` arba `A/src/sound_xmas.py:140`; `chair` `S2/episodes/inserts/follow-the-money/ftm_v7_sfx.py:24` | kodas gali. Geriau Tomo įrašas: tai 4 serijos pagrindinis garsas |
| Kava | `pour` `A/src/sound_day1.py:180`, `drip` :187; `sip` `A/payday/src/garsas.py:45` | pliūpsnis: `S2/fx/terrace/wine-splash.mp3`. `sip` Pam nedėti: ji negeria |
| Kritimas ir skarda | `crash` `A/src/ps_blind_sfx.py:101`; `clang` `garsas.py:31`; `car_door` `A/src/of_sound.py:87` | „stogo įlinkimo“ nėra. Kodas gali: žemas dūžis + `clang` + vienas skardos „pok“ |
| Tiesioginio eterio ženklas | `chime()` `S2/ruby-tv/ruby_tv_hero_sound_v1.py:45`; tema `S2/music-bank/ruby/good-morning-ruby-theme-a.mp3` (kilpa 4–12 s) | užtenka. Temą pirma pritildyti |
| Minia | `S2/episodes/inserts/new-year-2027/sfx/crowd.wav`, `S2/episodes/inserts/bugs-baby/film/sfx/crowd.wav`: šventės minia | vakaro gatvei netinka. Gatvei `city()` `S2/episodes/inserts/follow-the-money/ftm_street_sfx_v1.py:55` |
| Antrankiai | `ratchet()` `A/src/sound_bc_mix5.py:125` + `gun_click`; grandinėlė `jingle_chain` `A/src/sound_mf.py:130` | gatavo nėra, kodas sudeda |
| Lipduko plėšimas | `peel()` `hoodyz/gave-my-ai-my-phone-at-2-am/v6/mix.py:175`; `rip()` `hoodyz/token-limit/v3/sound.py:10` | užtenka; per garsas neturi būti „popierius perplyšo“ |
| Žingsniai, krepšys | `steps`, `creak`, `set_down` tame pačiame `ftm_street_sfx_v1.py:28,69,78` | užtenka |
| Muzika | `S2/music-bank/e17/e17-bed-1..3.mp3`, faktai `S2/music-bank/index.json` | 1, 2, 4 serijai: tas pats takelis visam ciklui. Išsirenka Tomas |

- 1 serija: be muzikos, tik kambarys. Tyla prieš „No.“ yra pokštas, bet ne skaitmeninis nulis.
- 3–5 serijos: viena gatvės aplinka ir viena Ruby tema, nes tai viena transliacija.
- Joks pokštas nelaikomas vien garsu. Žemas smūgis telefone dingsta, todėl jam reikia ir ryškaus garso viršuje.
- Kanono `trailer_sounds.py` (boom, thud, crack) minimas REUSABLES, bet vietinėje kanono kopijoje jo nėra **[N]**.

## 3. Judesys
Vartai M4: šūvyje nuo 1 s kas nors turi veikti ištisai ≥0,25 s, visame filme ≥40 % laiko. Vien burna, akys ar kvėpavimas yra „wriggle“, ne veiksmas. Kamera nesiskaito. M5: kodu lenkta figūra = lingavimas.
Kamera stovi. Kabančio vagies nesūpuoti ciklu: jis leidžiasi trūkčiojimais, tarp jų stovi.

| Šūvis | Kas iš tikrųjų juda | Ką imti | Rizika |
|---|---|---|---|
| 1.1 spyna, 2,5 s | ranka ir įrankis sukasi 2–3 kartus, spyna pasiduoda | naujas; balta rankovė | **didelė**: mažas judesys. Reikia didelio rankos pasukimo |
| 1.2 durys | abi sąvaros | `S2/location-code/s02_locations/entry.py` (`doors`, `facade`; tik pasiūlymas, Tomas nepatvirtino) | maža |
| 1.3 Dad taikosi | ginklo kėlimas, gaidukas | Tomo klipas | maža iki ~6 s; toliau beveik stovi, todėl ten eina rankos ir gaidukas |
| 1.4 rankos, „Are you open?“ „No.“ | dvi rankos kyla; Dad burna | burnos `S2/gemini-orders/father-faces/` | vidutinė: ginklas arti burnos |
| 1.5 užrakina, gatvė | ranka; gatvėje automobilis arba OPEN lentelė | `A/series/building-gemini-*` | gatvės 0,8 s kadrai <1 s, bet mažina viso filmo procentą |
| 2.1 „I'm a customer“, paltas, raktai | vagis įeina; Don metas paltą; delnas | `S2/characters/npc_walkers/crowd/cap_guy` (4 kadrai eisenai, telefonas rankoje); Don pozos `PH/don_gemini` | **didelė**: paltas ir perdavimas |
| 2.2 robotas, „Shh.“ | robotas pasvyra, Don pirštas | `S2/characters/gemini_arms_s2.py`, `robot_screen.py` | vidutinė: pasvirimas kodu gali kliūti M5 |
| 2.3 virvė ir langas | mazgas, vagis perlipa per palangę | naujas; Pam nugara `gemini_arms_s2.pam` | **didelė**: brangiausias naujas judesys |
| 2.4 Suzan | akys aukštyn, puodelis sustoja | next-table piešiniai (be judesio) | <1 s arba `--hold` tik Tomo žodžiu |
| 3.1 Ruby, virš jos kostiumas | Ruby rodo ranka; figūra slysta žemyn | `S2/runway/reusable/ruby-talk/`, lūpos `rp()` `S2/ruby-tv/04-door/film.py` | vidutinė: lange judesys per mažas vartams, veikti turi Ruby |
| 3.2 kamera į langą / Ruby lenda atgal ×3 | priartinimas; ji visa galva ir petys įlenda | tas pats | **didelė**: priartinimas neskaičiuojamas kaip veiksmas. Kas kartą naujas dalykas lange |
| 3.3 Cain moja, balta ranka, nėra krepšio | Cain ranka; svetima ranka; krepšys dingsta | `S2/ruby-tv/06-debate/draft.py`, `take/sit/`; perukas `wig()` | vidutinė |
| 3.4 Klientas prie TV | delnas uždengia langą ekrane | „uola“ `rock()` E04 `e04_film_v2.py:133` | maža: jis stovi, ranka veikia |
| 4.1 stalas, kava | stalas šoka, puodelis slenka, skystis | Pam `gemini_arms_s2.pam`; mug `e07_start_hands.py` | maža: stipriausias kadras |
| 4.2 žirklės, virvė | žirklės susiveda, galas atšoka | naujas (geometrija kodu) | maža |
| 4.3 kritimas pro Vale | vagis perkrenta kadrą per 6–10 kadrų, Vale stovi | `S2/location-pack/vale/` | šūvis <1 s: gerai |
| 4.4 ant stogo | stogas įlinksta, automobilis atšoka, Ruby krūpteli | naujas dūžis: 3–4 kadrų sustojimas, tada pjūvis | vidutinė |
| 4.5 Pam lange, tuščias puodelis | galva išlenda, puodelį apverčia | naujas langas | vidutinė |
| 5.1 „Not mine!“ dviese | abu atšoka nuo krepšio, Cain ranka lieka | `PH/cain_gemini/debate_v1/` (tik su krepšiu); „wig_jump“, „bag_tug“ kanone **[N]** | **didelė**: trys žmonės ir trys burnos |
| 5.2 perukas, lipdukas, liūtas | perukas krinta; lipdukas lupasi dideliu planu | `flywig` `S2/ruby-tv/06-debate/draft.py:162`; lipdukas `bag_yes.py`; liūtas `S2/props/bag_sheet_v3.py:42` | maža, jei didelis planas |
| 5.3 antrankiai | jis pats ištiesia rankas, vienas užsisega | naujas | vidutinė: 4 rankos |
| 5.4 Dad skaičiuoja, kumštis | pinigai, akys, kumštis auga iki viso ekrano | `PH/father_gemini/money_count_v1/cells/` (16 piešinių); kelias per TV `S2/episodes/running-gags/dad_report_tv.py` | vidutinė: „We're open.“ sakyti PRIEŠ kumštį arba rodyti jo veidą, kitaip kalbančio nematyti |

TV kambaryje visada rodo klipą, ne siūbuojamą nuotrauką (L336). 5 serijos TV vaizdas = tos pačios serijos gatvės kadrai.

## 4. Vartai
`R` = `/home/claude/ag/e04`. Prieš tai įrankius iškelti: `mkdir -p /tmp/hg; for t in motion_gate motion_gate_test loop_gate clip_lips splice_shot mouth_grid animation_check; do git -C $R show 5e729d0f:tools/$t.py > /tmp/hg/$t.py; done`
`shots.json` = `[["1.1", 0, 2.5], ...]`, tikri filmo pjūviai. Tomo „tinka“ po 1, 3, 4, 5, 8 ir 11 žingsnio.

| # | Žingsnis | Vartai | Komanda | Riba | Kada |
|---|---|---|---|---|---|
| 1 | Scenarijus | pokštas, eilutės | ranka: visos eilutės balsu; lentelė „eilutė → kas judina burną“ | fizinis pokštas iki 0:01; nė vieno tuščio langelio | prieš kadrus |
| 2 | Kanonas, šriftai | kopijos | `python3 tools/canon_sync.py`; `fc-list \| grep -i -e lilita -e inter` | exit 0; abu šriftai yra | sesijos pradžia |
| 3 | Kadrai | burbulai, zonos | filmo kode: `speech_gate.check(...)`, `zonegate.check([(vardas, box), ...])`; ofise `set_gate` | 0 klaidų; tekstas x 36–1044, y 192–1440, ne po mygtukais | kiekvienas kadras prieš siunčiant |
| 4 | Balsai | atpažinimas | filmo `voices.py` (Whisper viduje) | kiekviena eilutė suprasta atskirai ir mikse | po „tinka“ žodžiams |
| 5 | Judesio testas | M4, M5 | `python3 /tmp/hg/motion_gate.py TEST.mp4 --cuts shots.json` | PASS | sunkiausias šūvis, 540, prieš visą filmą |
| 6 | Juodraštis 540 | M1–M5 | `python3 /tmp/hg/motion_gate.py FILM.mp4 --cuts shots.json --voice t0,t1,x,y,w,h` (po vieną kiekvienai eilutei; box 1080×1920, lyginiai skaičiai) | M1 ≤30 stovinčių kadrų; M2 nė 100 ms <−60 dB; M3 burna ≥60 %; M4 0 blogų šūvių, filmas ≥40 %; M5 šūvis <25 %, filmas <8 % | kiekvienas renderis; kartą ir be `--cuts` |
| 7 | Lūpos | tinklelis | `python3 /tmp/hg/mouth_grid.py FILM.mp4 --voice ruby_1,t0,t1,x,y,w,h --out DIR` | akimis: m, b, p užčiaupta; tyloje burna užčiaupta | prieš siunčiant juodraštį |
| 7b | Lūpos klipe | laikas | `python3 /tmp/hg/clip_lips.py OURS.wav CLIP.mp4 --clip a,b --check "((u, c), ...)"` | vid. ≤60 ms, blogiausias ≤150 ms | tik kalbančiam klipui |
| 8 | Nebylus testas | šviežios akys | kadrų tinklelis žmonėms ar agentams, nemačiusiems scenarijaus | 4 iš 5 įvykių | po 6 ir 7 |
| 9 | Finalas 1080 | failas, tekstas, šuoliai | `python3 /tmp/hg/animation_check.py FILM.mp4 --repo $R --no-repo-gates --cuts shots.json --set-text OPEN UPTIMEZ --out DIR` (+ 6 žingsnis iš naujo) | F1–F4 be FAIL; 1080×1920, 30 k/s, BT.709, −14…−16 LUFS, ≤−1 dBTP | gatavas failas |
| 10 | Kalba finale | Whisper | iš `uptimez/src`: `python3 qa_ob_speech.py FILM.mp4 timing.json` | 2 langai iš 3 ≥75 % | gatavas failas |
| 10b | Kilpa | siūlė | `python3 /tmp/hg/loop_gate.py FILM.mp4 --bpm B --beats 4 --bars N` | exit 0 | tik jei Tomas nori kilpos. Tęsiniui L1, L4 gali kristi teisėtai |
| 11 | Vienas šūvis po finalo | tapatumas | `python3 /tmp/hg/splice_shot.py FILM.mp4 OUT.mp4 --from F0 --to F1 --shot NEW.mp4` | „all other frames identical True“ | tik pataisai |

- NOT RUN nėra PASS: `--no-repo-gates` praleidžia M ir L vartus, todėl juos leidžiame atskirai.
- `--hold VARDAS` tik kai pauzę pasirinko Tomas. Kol M4 krinta, 1080 nesiūloma.
- Vartai nemato: rankų, burbulų uodegų, veidų po mygtukais, daiktų tęstinumo, juoko. Ar girdisi gerai, sprendžia žmogus.
- Gyvas eteris (3–5) = Ruby užrašai `S2/runway/reusable/live-captions/rtvcap.py`; ofisas ir klubas = burbulai. Viename šūvyje ne abu.
- Tęstinumo lentelė ranka visoms serijoms: liūtas, virvė, krepšys, stogas, Don paltas, perukas.

## 5. Darbų eilė
**Daryti vieną kartą visoms:**

| Daiktas | Serijos | Kas laukia |
|---|---|---|
| Vagis: lapas, veidas, baltas kostiumas ir rankovės | 1–5 | viskas; 1 serijai užtenka rankovių |
| Fasadas su virvės linija (6, 5, 2 aukštas, stogas) | 1, 3, 4, 5 | visi gatvės kadrai |
| Transliacijos rėmas: Ruby, LIVE, užrašas, raudonas automobilis (sveikas / įlinkęs) | 3, 4, 5 | 3 serija |
| TV vaizdas = to rėmo kadrai | 3 (Klientas), 5 (Dad) | gatvės kadrai |
| Pam stalas su langu | 2, 4 | 2 ir 4 serija |
| Cain butas su langu | 3 | 3 serija |
| Krepšys: YES / lupasi / liūtas | 3, 4, 5 | 5 serijos pabaiga |
| Operatorius ir detektyvas | 3–5 (detektyvas ir 2) | balsas ir išvaizda |
| Garsų failas ir gatvės fonas | 1–5 | miksai |

**Lygiagrečiai:** (a) vagies lapas, (b) fasado linija, (c) trijų balsų kandidatai, (d) garsų failas, (e) langai Pam stalui ir Cain butui. Jie vienas kito nelaukia.
**Serijų gamyba:**
1. **1 serija**: daugiausia turim, vagies veido nereikia. Patikrina rankoves, liūtą, duris.
2. **Fasado ir virvės bandymas** (vienas judesio testas, ne serija): jei telefone nesiskaito, keičiasi 3 ir 4.
3. **4 serija**: stipriausias pokštas be žodžių. Joje gimsta stalas, langas, kritimas, įlinkęs stogas.
4. **2 serija**: naudoja 4-os stalą ir langą; virvės mazgas turi sutapti su 4-os.
5. **3 serija**: naudoja patikrintą fasadą ir transliacijos rėmą.
6. **5 serija**: paskutinė, nes jai reikia rėmo, stogo, krepšio, TV vaizdo ir abiejų naujų balsų.

Rodyti 1, 2, 3, 4, 5. Visų penkių žodžius ir kadrus patvirtinti PRIEŠ 4 serijos renderį, nes ji daroma ne iš eilės.

**Penkios rizikingiausios vietos**
1. **Virvė ir langai vienoje vertikalėje (3, 4).** Vagis per mažas telefone. Išeitis: Ruby kadras ir atskiras lango kadras vietoj vieno bendro.
2. **3 serijos kartojimas.** Priartinimas vartams nėra veiksmas, o trys vienodi įlindimai nuobodu. Išeitis: kas kartą didesnis Ruby kūno judesys ir naujas dalykas lange.
3. **Vagies nėra bibliotekoje.** `cap_guy` tėra 4 eisenos kadrai su telefonu rankoje. Lipimas, kritimas ir rankų ištiesimas reikalauja tikrų pozų.
4. **5 serija: trys žmonės, krepšys, trys burnos ir keturios rankos antrankiams.** Išeitis: vienas kadras = vienas veiksmas; dvi burnos tik per „Not mine!“.
5. **2 serija perkrauta** (paltas, raktai, robotas, virvė, langas, Suzan) ir gali neišlaikyti pokšto iki 0:01. Išeitis: pirmame kadre tik kostiumas, virvė ir krintantis paltas; jei netelpa, pirma krinta robotas.

**Tomui spręsti:** vagies, operatoriaus, detektyvo balsai; Dad klipo riba iki ~7,9 s; ar serijos yra kilpos; muzika 2 ir 4 serijai; ar jis įrašys stalo braukimą.
**Neatidaryta [N]:** kanono gagų klipai, `PH/` bibliotekos (keliai tik iš REUSABLES), `S2/kiosk`, `building-gemini` failai pilnu dydžiu, spalvos ir rankos 1 serijos kadruose.
