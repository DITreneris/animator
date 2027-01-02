# Pinigų vagystė: kadrai ir eilutės, 2–5 serijos (agentas B, 2026-12-31)

Viskas čia – **pasiūlymas savininkui**, niekas nenupiešta. **(S)** = nauja mano eilutė, koncepcijoje jos nėra. Visos kitos eilutės – iš koncepcijos.
Repo skaityta ties `5e729d0f`. „Kelias“ be pradžios = `uptimez/season-2/`.

## 0. Kas svarbiausia (perskaityk pirma)
1. **Krepšys dabar ne pas Cainą.** Baigtame *The Official Photo* Cainas krepšį pastumia Vale'ui ir išsėlina, Ruby eteryje sako „Mr. Vale?!“. Mūsų lankas eina po jo, o krepšys vėl ant Caino stalo. Reikia savininko sprendimo (7 skyrius, 1).
2. **Pastato paveiksle trūksta aukšto.** `building-gemini-bigshot-low-v1.png` rodo 5 aukštus, o kanonas yra 6 (`uptimez/series/building-set.md`; kavinės paveiksle teisingai 6). Reikia įterpti vieną tamsų aukštą.
3. **Virvės linija turi būti dešinė, 4-oji langų kolona.** Per vidurį virš durų yra stogelis: vagis kristų ant jo, ne ant mašinos. Kairę koloną dengia žibintas. 4-oji kolona (x apie 712–841 iš 1080) laisva ir nuo stogelio, ir nuo mygtukų juostos.
4. **Holo langas yra įmanomas,** tik iki šiol jis buvo kamerai už nugaros (2 skyrius).
5. **Baltas kostiumas gatvės plane per mažas:** apie 120 px iš 1920, telefono sraute apie 30 px. 3 serijos pradžiai reikia atskiro, sutirštinto kadro.

## 1. Bendros taisyklės šiems kadrams
- Koordinatės 1080×1920. Veidai ir daiktai: y 240–1440; kur y 760–1720, ten x iki 940.
- **LIVE** (ką filmuoja operatorius, kas matosi per TV): Ruby šou užrašų juosta, y 1310–1420, be burbulų. Kas ne vedėja, tam vardas: `CAIN: Not mine!`. **Kambarys, gatvė ne per kamerą:** tik burbulai.
- Laikas eilutei: žodžiai / 2,5 + 0,4 s pauzė. Visos eilutės žemiau telpa.
- Kamera stovi. Juda tik operatoriaus kamera (3 ir 4 serija), nes ji pati yra juokas. Joks drebėjimas.
- Ruby ranka su mikrofonu tik ištiesta (`runway/reusable/ruby-mic/`). Sulenkta prie burnos uždrausta. Kai ji kalba viena: `ruby_R01` arba `ruby-talk`.
- Vagis: bibliotekoje yra ne tik `cap_guy`, bet ir **`crowd/mobster`** (skrybėlė, dryžuotas kostiumas) ir **`crowd/burglar`**. `mobster`, perdažytas baltai ir be akinių, arčiau „italų mafijos“. Akys būtinos: 5 serijoje jis turi atpažinti liūtą.

## 2. Ar tai fiziškai įmanoma
| Klausimas | Atsakymas | Ką daryti |
|---|---|---|
| Holas be lango | Užrakintame holo kadre lango nėra, bet iš gatvės 6 aukštas yra ištisa šviesi stiklo juosta su stalu, lempa ir kėde. `building-gemini-landing-office-v1.png` per duris irgi rodo langus ir stalą. Langų siena tiesiog yra už mūsų kameros | Naujas **atvirkštinis holo planas** (H-R): langas, stalas prie jo, kavos aparatas kairėje. Vienas paveikslas 2 ir 4 serijai. Seno kadro neliesti |
| Ar juosta atsidaro | Nupiešta kaip vientisas stiklas | H-R plane viena stiklo dalis varstoma; ta pati dalis ir lauke. (*Didysis sprogimas* vieną 6 aukšto stiklą išmušė, bet 2 sezono paveiksluose jis sveikas, tad tuo nesiremti) |
| Pam stalas ir virvė | Stalas nestovi ant ratukų, žmogus sunkesnis, tad jis slysta prie lango ir **atsiremia į palangę**. Tiki, jei tarp stalo ir lango yra apie 1 m | Trys trūkčiojimai po ~30 cm. Ant šio stalo stovi ir skaitiklio kompiuteris: rodyti užverstą, kad nekiltų MENTIONS klausimas (S2) |
| „Kiekvienas metras traukia stalą“ | Netikslu: jei jis leidžiasi rankomis, stalas juda tik nuo trūktelėjimų | Rodyti porą: balta koja žemyn – stalas šokteli |
| „Virvės galas atšoka“ | Perkirpta įtempta virvė lekia **pro langą lauk** | Rodyti taip. Ant stalo lieka tik mazgas |
| Kritimas ant mašinos | Vagis krenta stačiai palei sieną, o kelkraštis nuo sienos per 3–4 m. Ant prie bordiūro stovinčios mašinos nepataikytų | Donas pastatė ją **ant šaligatvio, prie pat sienos**. Tinka jo būdui, atskirai nerodom |
| Kritimas pro Vale | Kad skristų pro 2 aukštą, kerpant virvę jis turi būti ties 4–3 aukštu, ne prie 5-ojo | 4 serijos 3 kadre jis jau žemiau Caino lango |
| Balta ranka už Caino | Vagis lauke, Cainas stovi lange: ranka iš už nugaros neįmanoma, jei vagis tebekabo | Langas dviejų dalių: Cainas kairėje, dešinė atvira. Per Ruby „On me.“ vagis spėja įlipti. Ranka ateina iš dešinės |
| Ruby įlenda į priartintą kadrą | Kamera žiūri į 5 aukštą, Ruby stovi žemai: tikrai ji ten nepatektų | Ji prieina prie pat objektyvo ir **iškyla iš apačios**. Skaitosi kaip įkyrumas, tikslios optikos niekas netikrins |
| Suzan pakelia akis į langą | Koncepcijoje ji žiūri į langą, tada mums matosi tik jos nugara | Abu sėdi **profiliu** prie `06_Cafe_base` stalo: Suzan kairėje, detektyvas dešinėje, jo laikraštis – siena tarp jo ir lango |

## 3. ZERO CUSTOMERS (2 serija, 26 s)
**Juokas:** vagis visiems sako, kas jis, o jį palaiko kabykla.

| # | s | Kadras | Kas kur, vienas veiksmas | Eilutė | Sujungimas |
|---|---|---|---|---|---|
| 1 | 0–3.2 | holas, iki kelių | Vagis centre (x 540), baltas, virvės ritė ant peties, matosi nuo 0 kadro. Donas įeina iš kairės nesustodamas. **0:00.9 paltas nukrenta vagiui ant peties** | THIEF "Good evening. I'm a customer." | Dono ranka tęsia judesį → 2 |
| 2 | 3.2–4.8 | stambiai, delnas | Vagis dar laiko delną ištiestą sveikintis. Raktai su mažute raudona mašina krenta į jį | – | pirštai užsidaro → 3 |
| 3 | 4.8–9.2 | holas, trise | Vagis centre kaip kabykla. Robotas atrieda dešinėje (x<900) ir atsiremia į jį. Donas kairėje, žiūri į duris, ne į jį | ROBOT "Zero results." / DON "Shh. We're looking for customers." | Donas nueina iš kadro → 4 |
| 4 | 9.2–11.0 | stambiai, vagis | Akys kairėn, dešinėn. Niekas nežiūri. Lėtai supranta. **Čia serijos posūkis** | – | akys sustoja ties kažkuo už mūsų → 5 |
| 5 | 11.0–14.4 | H-R, vidutinis | Langas, Pam stalas prieky, Pam kairėje nugara prie aparato. Vagis, pasilenkęs prie stalo kojos, kilsteli skrybėlę | THIEF "May I? I'm a customer." (S) / PAM "Sure." (S), neatsisuka | rankos leidžiasi prie kojos → 6 |
| 6 | 14.4–16.0 | stambiai, stalo koja | Mazgas užtraukiamas. Tvarkingas, su kilpute | – | virvė nusidriekia aukštyn → 7 |
| 7 | 16.0–19.2 | H-R, bendras | Vagis sėdi ant palangės. Gilumoje Pam nugara. Nusileidžia iš kadro; virvė įsitempia, stalas pašoka per sprindį | THIEF "Thank you. Goodbye." (S) | virvė žemyn → 8 |
| 8 | 19.2–22.2 | lauke, tik 6–5 aukštas, vagis ~600 px | Baltas kostiumas ant virvės tarp dviejų šviesių langų, paltas plevėsuoja kaip apsiaustas | – | iš šito aukščio → 9 |
| 9 | 22.2–24.6 | kavinė, abu profiliu | Suzan pakelia akis į langą. Laikraštis dešinėje nejuda | – | tas pats žvilgsnis arčiau → 10 |
| 10 | 24.6–26.0 | stambiai, Suzan | Palaukia. Nuleidžia akis į puodelį ir geria | – | į 3 seriją |

- **Kodėl pridėta 5 eilutė:** 4 serijoje Pam sako „Oh no. A customer.“, bet pagal koncepciją ji jo nei matė, nei girdėjo: žodis neturi iš kur ateiti. Dabar ji leido neatsisukusi. Juokas tas pats, tik stipresnis.
- **Nesiskaitys:** paltas ant pečių paslėptų baltą kostiumą, o 3 ir 5 serija remiasi baltu. Paltas ant **vieno peties**, lauke surištas rankovėmis kaip apsiaustas, tamsus.
- **Nesiskaitys:** kavinės lange vagis būtų apie 45 px. Todėl prieš tai 8 kadras; kavinės lange užtenka balto taško.
- **Be garso:** 1 kadre „pirkėjas“ nesimato, bet žmogus su virve, kuriam užmeta paltą, suprantamas ir taip.
- **Jei per ilga:** pirma krenta 6, tada 10. 4 neliesti.

## 4. NOTHING HAPPENS HERE (3 serija, 26 s)
**Juokas:** operatorius mato vagystę, Ruby mato tik save. Viskas LIVE (juosta), išskyrus 7.

| # | s | Kadras | Kas kur, vienas veiksmas | Eilutė | Sujungimas |
|---|---|---|---|---|---|
| 1 | 0–3.4 | LIVE, iš apačios | Ruby iki juosmens kairėje (x 180–600, veidas y 760–1100). Už jos sveika raudona mašina. Viršuje dešinėje (x 620–880, y 280–620) šviesus langas, prie jo balta figūra **jau kojomis maskatuoja** | RUBY "Live from the safest street in town!" | → 2 be kirpimo |
| 2 | 3.4–4.8 | LIVE, tas pats | Ruby šypsosi mums. Kamera krūpteli link lango | CAMERA: "Behind you!" | greitas priartinimas 8–10 kadrų → 3 |
| 3 | 4.8–6.8 | LIVE, langas ×1 | Vagis kojomis ant palangės. Viduje Cainas nugara, taisosi šypseną prie lempos. Ant stalo žalias krepšys su YES. | – | iš apačios iškyla Ruby → 4 |
| 4 | 6.8–8.6 | LIVE, labai stambiai | Ruby veidas uždengia langą | RUBY "On me." | kamera pro ją vėl į langą → 5 |
| 5 | 8.6–11.0 | LIVE, langas ×2 | Cainas kairėje pusėje **moja kamerai**. Už jo iš dešinės balta ranka ant krepšio rankenos | – | iškyla Ruby → 6 |
| 6 | 11.0–12.8 | LIVE, dar stambiau | Ta pati Ruby, šypsena platesnė, traukia objektyvą į save | RUBY "On me." (kitas įrašas, lėčiau) | tas pats vaizdas televizoriuje → 7 |
| 7 | 12.8–14.2 | CEO kabinetas, TV ir Klientas | Ekrane 1 kadro vaizdas. Klientas delnu uždengia langą, lieka tik Ruby. Šypsosi | – | jo ranka nusileidžia → 8 |
| 8 | 14.2–18.4 | LIVE, langas ×3 | Stalas tuščias, tik apskritimas dulkėse. Cainas atsisuka į stalą (1.2 s), į mus; **perukas atsistoja** | CAIN: "Everything's fine!" | kamera traukiasi pati → 9 |
| 9 | 18.4–22.6 | LIVE, 1 kadro rėmas | Ruby ta pati, lange tuščia, vagis jau **žemiau** lango, su krepšiu. Ji nugara į jį | RUBY "See? Nothing happens here." (S) | → 10 |
| 10 | 22.6–26.0 | LIVE | Ruby dengia vaizdą veidu; šone, kairiau jos skruosto, lėtai leidžiasi balta koja ir krepšys | – | koja žemyn → 4 serijos stalas |

- **(S) 9 eilutė:** serijos pavadinimo koncepcijoje niekas neištaria. Be jos po Caino juokas neužsidaro.
- **„Behind you!“** sako žmogus, kurio nematyti. Tinka tik kaip juosta su vardu CAMERA. Jo nugaros su kamera (`A_wide_cameraman.jpg`) čia nerodyti: nupieštas prie terasos ir Kliento, reikėtų atskirai iškirpti.
- **Klientas neturėtų kristi pirmas.** Jis pats nešė pirmąjį krepšį, o pagal S13 „niekada į jį nepažiūri“. Delnas ant lango kaip tik paaiškina, kodėl jis vagystės nemato. Jei per ilga, pirma trumpinti 10 (iki 2 s).
- **Nesiskaitys:** gestų trys, vietos lange mažai. Kiekviename priartinime tik **vienas** naujas dalykas: ×1 kojos, ×2 ranka, ×3 tuščias stalas.
- **Vaizdas pro Caino langą iš lauko nenupieštas** (`42a_flat_4` yra iš vidaus, be lango). Vienas naujas paveikslas, trys būsenos. Aukso rėmo su portretu jame nerodyti.
- **Finalo gagas:** *The Wrong Floor* prasideda Cainu, mojančiu iš to paties 5 aukšto lango. 5 kadras tą pozą išleidžia anksčiau. Mano nuomone tai padeda (pažįstamas langas), bet tegu mojuoja su kostiumu, ne su purpuriniu chalatu.

## 5. ONE SIP (4 serija, 30 s)
**Juokas:** Pam gelbsti savo kavą ir nežinodama pagauna vagį.

| # | s | Kadras | Kas kur, vienas veiksmas | Eilutė | Sujungimas |
|---|---|---|---|---|---|
| 1 | 0–1.8 | H-R, vidutinis | Pam prie stalo, puodelis prie lūpų. **0:00.7 stalas šokteli link lango**, kava pro šalį | – | stalo judesys → 2 |
| 2 | 1.8–3.6 | lauke, stambiai | Balta koja žemyn nuo atbrailos, krepšys, virvė | – | koja žemyn = stalas šokteli → 3 |
| 3 | 3.6–5.6 | H-R | Pam priėjo paskui stalą, vėl kelia. Antras šuolis, didesnis. Ant grindų kava | – | ji žiūri žemyn → 4 |
| 4 | 5.6–8.6 | H-R, arčiau | Mazgas ant stalo kojos. Pam ima žirkles iš stiklinės | PAM "Who tied this here?" | žirklės prasižioja → 5 |
| 5 | 8.6–10.0 | stambiai | **Kirpt.** Galas išlekia pro langą, stalas sustoja prie palangės | – | galas pro langą → 6 |
| 6 | 10.0–11.6 | lauke, ties 4–3 aukštu | Vagis dar kabo 0.4 s, žiūri į laisvą virvę, krenta | – | baltas brūkšnys žemyn → 7 |
| 7 | 11.6–12.6 | lauke, Vale langas per visą kadrą | Vale nugara, prie mikrofono, skylė lubose, kreivas neonas. Tarp mūsų ir stiklo pralekia balta | – | žemyn → 8 |
| 8 | 12.6–15.6 | LIVE, 3 serijos rėmas | Ruby kalba. **Už jos vagis ant stogo: stogas įlinksta.** Jos plaukai pūsteli į priekį, šypsena ta pati | RUBY "The safest street..." (trenksmas) "...in town!" (S) | į viršų → 9 |
| 9 | 15.6–18.4 | 6 aukšto langas, iš lauko | Pam galva pro langą, žiūri žemyn | PAM "Oh no." (pauzė) "A customer." | galva atgal → 10 |
| 10 | 18.4–20.4 | H-R, stambiai | Pam kelia puodelį. Tuščias. Apverčia: vienas lašas | – | lašas krenta → 11 |
| 11 | 20.4–24.8 | LIVE | Kamera **pirmą kartą pati** nusisuka nuo Ruby. Vagis ant įlinkusio stogo, krepšys ant krūtinės, žiūri į objektyvą | THIEF: "Finally." (pauzė) "Somebody sees me." | kažkas dar pamatė → 12 |
| 12 | 24.8–26.4 | kavinė, kaip 2 serijoje | Laikraštis nusileidžia, pirmą kartą matom detektyvo akis. Suzan geria | – | laikraštis žemyn → 13 |
| 13 | 26.4–30.0 | prie mašinos, trise | Detektyvas pakelia krepšį už rankenos (x 540, y 900–1200). 28.6 s iš dešinės ant rankenos nusileidžia **dar viena ranka** Caino rankove | DETECTIVE "Whose is this?" | ta ranka → 5 serija |

- **Nesiskaitys be 2 kadro:** žiūrovas turi matyti, kad stalą traukia vagis. Dviejų porų užtenka; trečia nereikalinga.
- **13 kadras pridėjo Caino ranką:** kitaip 5 serijos pradžioje jis jau stovi apačioje, o prieš akimirką buvo 5 aukšte. Ranka paaiškina: atbėgo pasiimti savo krepšio.
- **Caino rankovė:** jo dešinė pusė mėlyna, kairė raudona. Kuri ranka ir kokia spalva, nustatyti pagal `characters/politician/SOT_politician_v2.png`.
- **Vale tik iš lauko.** Vidaus paveiksle `30b` atviras tarpas yra dešiniame krašte (x>900), po mygtukais.
- **Vagis turi iškart pajudėti ir prabilti:** niekas nesužeistas. Lūžta tik mašina.
- 13 kadrų per 30 s – daug. Jei per ilga: krenta 7, tada 12 sutrumpinti iki 1 s. 10 neliesti: tai Pam sezoninis juokas (G1).

## 6. NOT MINE (5 serija, 28 s)
**Juokas:** visi atsisako to, ką laiko rankoje.

| # | s | Kadras | Kas kur, vienas veiksmas | Eilutė | Sujungimas |
|---|---|---|---|---|---|
| 1 | 0–2.6 | LIVE, trise | Krepšys centre, **YES. į mus**. Vagis kairėje, delnai aukštyn. Cainas dešinėje (veidas x<900), viena ranka mostu „ne“, kita **ant rankenos**. Tarp jų Ruby mikrofonas. Už jų įlinkęs stogas | THIEF + CAIN: "Not mine!" (balsas nuo 0:00.4) | mikrofonas pasisuka į Cainą → 2 |
| 2 | 2.6–5.8 | LIVE, stambiai | Cainas šypsosi į kamerą. Detektyvo ranka traukia krepšį, Caino ranka važiuoja kartu | CAIN: "Never saw it!" (S) | trūktelėjimas → 3 |
| 3 | 5.8–7.6 | LIVE | Krepšys atsidaro; perukas šokteli nuo melo ir **įkrenta į krepšį**. Cainas plikas, šypsena ta pati | – | detektyvas kiša ranką → 4 |
| 4 | 7.6–11.2 | LIVE, dviese | Detektyvas kairėje laiko peruką dviem pirštais. Cainas neatsisuka | DETECTIVE: "And this?" / CAIN: "Not mine!" | krepšys pasisuka šonu → 5 |
| 5 | 11.2–13.4 | stambiai, krepšys | YES. lipdukas atsiklijuoja ir nukrenta. **Liūtas.** Palaikyti 1 s | – | liūtas → 6 |
| 6 | 13.4–15.6 | stambiai, vagis + įkarpa | Akys į liūtą. 0.7 s 1 serijos klubo durys, tas pats liūtas tame pačiame kadro taške. Vėl akys | – | akys žemyn į savo rankas → 7 |
| 7 | 15.6–19.0 | prie mašinos, dviese | Vagis pats ištiesia riešus. Mažyčiai antrankiai: klik. Lengviau atsikvepia | THIEF "Arrest me. Please." (S) | iš šono ateina Donas → 8 |
| 8 | 19.0–21.2 | dviese | Donas nusiima nuo vagio savo paltą, purto, **tada** pamato stogą. Krepšio šitame kadre nėra | – | tas pats vaizdas per TV → 9 |
| 9 | 21.2–24.4 | klubas: TV viršuje, Tėtis po juo | TV: vagis ir krepšys su liūtu. Tėtis skaičiuoja, rankos sustoja, pakelia akis | DAD "My money." | jis pakelia kumštį → 10 |
| 10 | 24.4–25.8 | TV per visą kadrą | Kumštis bordo rankove uždengia visą ekraną. Tamsu | – | tamsa atsitraukia → 11 |
| 11 | 25.8–28.0 | stambiai, Tėtis | Nesišypso. Žiūri į mus kaip 1 serijoje, **be revolverio** | DAD "We're open." | ratas į 1 seriją „We're closed“ |

- **Stiprus dalykas nemokamai:** krepšys sako YES., Cainas sako „Not mine!“. Lipduką nuo pirmo kadro laikyti atsuktą į mus.
- **(S) 7 eilutė:** ištiesti riešai be žodžio gali atrodyti kaip pasidavimas. Prašymas parodo, kad kalėjimas jam geriau negu Tėtis.
- **Nesiskaitys be 1 serijos:** 6 kadro įkarpa ir „We're open.“ remiasi 1 serija. Atskirai 5 serijoje lieka tik peruko juokas. Todėl leisti iš eilės ir greitai, o 1 serijoje liūtą rodyti stambiai.
- **Per daug juokų:** perukas (viduryje) ir Tėtis (gale) – du. Donas – trečias, todėl be eilutės. Jei per ilga, **pirmas krenta 8**; paltas tada lieka vagiui, ir tai reikia priimti.
- **Per daug žmonių:** Ruby, operatorius, vagis, Cainas, detektyvas, Donas – šeši vienoje vietoje. Ruby čia tik ranka su mikrofonu, operatorius tik LIVE rėmas.
- **Tėčio TV kabo jam už nugaros virš suoliuko** (užrakintas klubas). 9 kadre jis žvelgia aukštyn atsisukęs per petį; 10 kadras yra atskiras, iš jo pusės.

## 7. Prieštaravimai ir taisymai
| # | Kas nesutampa | Šaltinis | Taisymas |
|---|---|---|---|
| 1 | Krepšys liko pas Vale; eteryje pinigus paėmė „Mr. Vale“ | *Official Photo*, `.../word-of-mouth/README.md` | **A (siūlau):** tai antras krepšys. Klientas nuo šiol nešioja Tėčio pinigus, tad naujas – natūralus, ir „My money.“ skamba stipriau. Kadro nereikia, tik įrašas. **B:** lanką rodyti prieš *Official Photo* (keičia jo pasirinkimą) |
| 2 | Liūtas niekada nerodomas viešai, žmonės nesužino, kieno pinigai | S13; *The Debate* ir *Official Photo* taisyklės | 5 serijoje jis matosi eteryje. Leisti, jei niekas nepakomentuoja: visi žiūri į pliką galvą. Reikia savininko „taip“ ir įrašo į paslapčių knygą |
| 3 | Ruby liūtą turėtų pažinti: ji reklamavo klubą | *What Door?* | Ji tyli, nes Tėtis moka. Jos veido 5 kadre nerodyti |
| 4 | Donas liūtą jau matė įraše | S13, E05 „Great lighting.“ | Nesutrikdo: jis krepšio nesuprato. 8 kadre krepšio nėra |
| 5 | „Niekas filme peruko nekomentuoja“ (siūlymas, ne savininko pasirinkimas) | `politician-family-v1.md` | „And this?“ yra komentaras, bet be jo nėra juokų. Palikti, savininkui pasakyti |
| 6 | Perukas ką tik nuskrido *Official Photo* | ten pat | 3 serijoje tik atsistoja, 5 serijoje įkrenta. Neskraidinti |
| 7 | „Looking for customers“, o E09 Donas populiariausias mieste | E04–E09 | Suprantama kaip „naujų“. Tinka |
| 8 | Raudona mašina *My Turn* stovi po DOWNTIME langu | savininko atmintis | 2 serijoje Donas ką tik atvažiavo, raktai dar rankoje |
| 9 | Raudonas raktų pakabukas yra Pam statymo daiktas (G6) | koncepcija v4, daiktų lentelė | Šitie raktai kitos formos: žiedas su maža mašinėle, ne pultelis |
| 10 | Finalo 5 aukšto lange viršuje išmušamas stiklas | *The Wrong Floor*, 1 kadras | Tas pats langas ir ta pati kolona visur. Niekas nesako aukšto numerio |

„Must not break“ patikra: žodžių „Dad“, „club“, „wrong floor“ eilutėse nėra; Mom, Zoe, šeimos portreto, rožių nėra; revolveris tik 1 serijoje; Pam negeria ir jos nėra 5 serijoje; Klientas 5 serijos nežiūri; niekas nesužeistas. **Vienintelis tikras lūžis – 2 eilutė.**

## 8. Ką pirma bandyti kaip nejudantį kadrą
| Eilė | Kadras | Kodėl |
|---|---|---|
| 1 | 3/1 | Ar baltas kostiumas virš Ruby matosi 270 px plotyje per 1 s. Jei ne, visa 3 serija negyva |
| 2 | 4/1 su H-R planu | Naujas langas, stalas, tarpas iki lango; ar tai dar „mūsų“ holas |
| 3 | 3/5 | Trys sluoksniai lange: Cainas, ranka, krepšys |
| 4 | 5/1 | Keturios rankos, krepšys, mikrofonas, du veidai, viskas x<940 |
| 5 | 4/8 | Ruby, mašina ir vagis vienu metu virš y 1440 |
| 6 | 2/1 | Paltas neturi paslėpti balto kostiumo ir virvės |
| 7 | 5/5–5/6 | Ar liūtas ant krepšio ir ant durų atrodo tas pats |
| 8 | 2/8 | Pastatas su 6 aukštais, trys šviesūs langai vienoje linijoje |
| 9 | 5/10 | Ar kumštis ekrane atpažįstamas kaip Tėčio |

## 9. Savininko sprendimai
1. Krepšys: **A** antras krepšys · B lankas prieš *Official Photo*.
2. Liūtas eteryje: **A** taip, niekas nepakomentuoja · B TV rodo tik vagį, Tėtis atpažįsta jį, ne liūtą.
3. Naujos eilutės (S): 2/5, 2/7, 3/9, 4/8, 5/2, 5/7. Būtina tik **2/5**; labiausiai siūlau dar 3/9 ir 5/7.
