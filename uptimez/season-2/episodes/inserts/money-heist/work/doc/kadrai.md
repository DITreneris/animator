# Pinigų vagystė: 2–5 serijų gagų lentelės ir kadrai

2027-01-01, 17:45. **Tomas: „tinka“ (17:19)**, su trim siužeto pakeitimais: Pam vagystės nemato, tik randa virvę; krepšį nuo palangės numeta pats Cain; 5 serijoje krepšį laiko Filipe, lipduką atklijuoja Pam kava. Kadrai: `heist/serijos/s2…s5/kadrai.png`, kodas `build.py`. Lapai: Cain 16, Pam 16, Suzan 8, tyrėjas 16 (`heist/namas/H/poz/`).

## Tomo /grill-me sprendimai (2027-01-01, 17:50). Galioja prieš lenteles žemiau
| # | Klausimas | Pasirinkta |
|---|---|---|
| 1 | Ruby | tik savo pokštui. 2: pirmas bendras kadras ir veidrodėlio finalas (trys lūpdažio judesiai išmetami). 3: jos nėra. 4: tik pabaigoje, „Nothing ever happens here.“ 5: tik LIVE televizoriuje, gatvėje tyrėjas ir Filipe |
| 2 | Kamera | hibridas pagal seriją. 2 ir 4: bendras planas, vienas priartinimas, kamera kartu su liftu arba Filipe, gale vienas atitraukimas. 5: stovi visą laiką, tik krepšys su liūtu stambiai |
| 3 | „Going Up“ pradžia | krepšys jau ore 0,0 s, „Guard this.“, liftas iškart krenta; Filipe lifte 2,5 s; serija apie 24 s |
| 4 | Replikos | Otto 2 serijoje tyli: mirkteli ir įjungia grąžtą. „Open wide!“ tampa pirma jo replika 4 serijoje. „Vote Cain!“ lieka |
| 5 | 5 serijos pradžia | tyrėjas „Who saw this?“, Filipe „Me.“, niekas neatsisuka; vėliau ranka vis aukščiau. Naujas Runway įrašas, apie 1 kreditą |

Iš audito 8,7/10 be klausimo paimta: aktyvus langas ryškesnis už kitus; žirklių užsidarymas, virvės atsiskyrimas ir pauzė prieš kritimą; mašina nebedidinama. Neimta: 70 % bendro plano.

**Aklas testas be garso, du žiūrovai (jų aplinkoje matėsi projekto užrašai, todėl „suprato“ vertinti atsargiai):** 2 serija 7 ir 7, 3 serija 8 ir 8, 4 serija 7 ir 7, 5 serija 7 ir 8. Geriausias pokštas abiem: „Basta!“ – „Okay.“ – čikšt. Abu žiūrėtų toliau.
| Kas nesuprasta | Būklė |
|---|---|
| Veiksmas namo langeliuose per mažas | siūloma kamera, važiuojanti su liftu (`s2/arciau.py`, `Kamera_A_B.png`), laukia Tomo |
| Vale „Seen it.“ | pakeista į „Not impressed.“ |
| Puodelis ant kito stalo (3 serija) | pataisyta: nuo pirmo kadro stovi ant pririšto stalo |
| Paciento kojos atrodė kaip lavonas | pataisyta: matosi galva |
| Kava atrodė kaip vamzdis | pataisyta: didelis apvirtęs puodelis; juostoje tekės iš viršaus |
| Kaip krepšys laikosi prie Cain lango | spręsti judesiu: Cain jį pats nustumia |
| Filipe ranka 5 serijoje atrodė kaip pamojavimas | siūloma replika „Me.“, laukia Tomo |
| 2–4 kadrai 5 serijoje lėti | trumpinti juodraštyje |

Sutvarkyta: Filipe dydis ant kapoto (0,72) ir mašinos vieta 4 ir 5 serijose vienodi; krepšys lauke su šviesiu kraštu (`serijos/bendra.py`).

---

## Kas pakeista po lentelių (2027-01-01, 20:30). Galioja prieš lenteles žemiau
**2 serija „Going Up“, 27,6 s:** virvės nėra; Filipe įeina pro stiklines UPTIMEZ duris (Tomo klipas); krepšį pavagia sėlindamas, robotas pamato, užsimerkia ir apsimeta nieko nematęs; robotas 75 % dydžio. Kodas: `s2/film.py`.

**4 serija „Going Down“, kadrai v4, 29 vnt.** (`s4/gd_v4.py`): Pam kerpa tarp savo kumščio ir lango, lieka du galai; Filipe krinta kartu su ilguoju; krepšys nuo pradžios stovi ant Cain palangės; Cain purto visą kabantį žmogų; storos palangės, Vale lūžta matomai („Safe?“ – „Obviously.“); Filipe išdaužia tyrėjo langą ir įsikimba į rėmą; šuolis lanku, smūgis į kapotą stambiai; Cain uždaro langą ir rėmu nustumia krepšį; Filipe ant kapoto ištiesia rankas ir pagauna; finale už Ruby Mr. Mustard su lupa nueina į priešingą pusę nuo vagies.

**5 serija „Not Mine“, Mr. Mustard pistoletas (Claude sprendimas, Tomas 21:00 paliko spręsti):** jis ramiai valo pistoletą ir klausia „Who saw this?“, todėl niekas nedrįsta atsakyti; tada netyčia iššauna į gatvės žibintą, nušoka jo kepurė ir užgęsta visi tušti langai (2 eilutės „Klakt“ gauna priežastį). Niekas nesužeidžiamas. Namuose (2 ir 4 serijos) jo ginklas yra pultelis.

---

# Going Up – gegų lentelė (2 serija)

**Idėja vienu sakiniu:** vagis su virve kyla liftu pro visą namą, visi jį pamato ir kiekvienas rūpinasi tik savimi, o Ruby, vienintelė su veidrodžiu, kuriame jis matosi, žiūri tik į savo lūpas.

**Trukmė: 26,0 s.** Kamera stovi vietoje, vienas įkirtimas (veidrodis).

| nr | s (nuo–iki) | kas vyksta | langas / vieta | žodžiai | iš ko darom (yra / trūksta) | kadras |
|---|---|---|---|---|---|---|
| 1 | 0,0–1,5 | Namas tamsus, šviečia tik viršus. 0,0 s: Cain jau stovi atidarytame lifte su žaliu krepšiu. 0,4 s: krepšys ant roboto stalo, stalas dunksteli. Cain pakelia pirštą. | V aukštas, 3 langas + liftas | Cain: „Guard this.“ | Cain 08 (lipdukas YES. uždėtas) ir 10, robotas, krepšys – yra | 1 (`st/01a.png`, `st/01.png`) |
| 2 | 1,5–3,0 | Durys užsidaro, liftas nuleidžia Cainą vienu aukštu. Užsidega jo virtuvė, jis ten stovi. | IV, 3 langas | – | Cain 16 – yra | 2 |
| 3 | 3,0–4,6 | Tuščias liftas krenta žemyn. Auksinėse duryse praeina siluetas su virve. | įėjimas + liftas | – | Filipe 05, patamsintas – yra | 2 |
| 4 | 4,6–7,2 | Filipe lifte. Užsidega Otto su grąžtu. Filipe atšoka, durys užsidaro jam prieš nosį. | I, 1 langas | Otto: „First tooth free!“ | Otto su grąžtu, Filipe reakcijos 5 – yra | 3 |
| 5 | 7,2–10,0 | 0,7 s kyla, sustoja. Tyrėjas nutildo vagį, nes žiūri TV. Vagis klusniai prideda pirštą prie lūpų. Per TV tiesiogiai rodo, kaip Ruby dažosi. **Ruby 1:** lūpdažis nuo kampo iki vidurio. | II, 2 ir 3 langai | Tyrėjas: „Shh!“ | tyrėjas 03 → 02, Filipe reakcijos 12, TV – yra | 4 |
| 6 | 10,0–12,8 | 0,7 s kyla. Filipe išskečia rankas kaip žvaigždė. Vale pakelia delną. **Ruby 2:** lūpdažis į kitą pusę. | III, 2 langas | Vale: „Not impressed.“ | Vale su delnu, Filipe tarp 3 – yra | 5 |
| 7 | 12,8–16,4 | 0,7 s kyla. Durys atsidaro, Cain įžengia ir tris kartus papurto ranką žmogui, kuris tuoj pavogs jo krepšį. Liftas išvažiuoja, Cain lieka su ištiesta ranka. | IV, 3 langas + liftas | Cain: „Vote Cain!“ | Cain 01 ir 02, Filipe reakcijos 3 – yra | 6 |
| 8 | 16,4–19,6 | 0,7 s kyla. Filipe pakelia rankas, roboto spindulys nueina per jį ir per virvę. Robotas šypsosi. **Ruby 3:** greitas brūkšnis atgal. | V, 3 langas + liftas | Robotas: „Zero results.“ | robotas, spindulys kodu, Filipe reakcijos 1 – yra | 7 |
| 9 | 19,6–21,6 | Filipe lifto duryse jau laiko krepšį. Stalas tuščias, robotas vis dar šypsosi. Pam langas tamsus. | V, 3 langas + liftas | Filipe: „Perfetto.“ | Filipe reakcijos 16, krepšys – yra | 8 |
| 10 | 21,6–23,8 | Įkirtimas: Ruby veidrodis. Jos veidas, virš galvos Filipe su krepšiu (YES. atvirkščias) ir robotas. Ji prisimerkia. Žiūrovas laukia, kad pamatys. | veidrodis | – | veidrodis ir ranka iš R16, veidas R11, tikras namas – yra. Prisimerkusios akys – **trūksta** | 9 |
| 11 | 23,8–26,0 | Ji pasuka veidrodį: langas išslysta, lieka tik lūpos. 0,8 s tylos. | veidrodis | Ruby: „Perfect.“ | tas pats, yra | 10 |

## Lifto ritmas
Kyla 0,7 s → sustoja, užsidega lemputė → užsidega langas ir gegas (apie 1,5 s) → viskas sustingsta → pajuda tik Ruby (0,4 s) → kyla. Kai kyla liftas, langai stovi. Ruby juda tik tada, kai stovi visa kita. IV aukšte Ruby nejuda: ten svarbiausia ranka. V aukšte lifto durys atsidaro antrą kartą, toje pačioje vietoje kaip pradžioje.

## Kas auga
- Šviesa: 1 langas → 6 langai (ir liftas).
- Artumas: Otto siūlo iš toli → tyrėjas nutildo → Vale atstumia → Cain paspaudžia ranką → robotas peršviečia ir praleidžia.
- Filipe drąsa: išsigando → slepiasi → puikuojasi → sveikinasi → pasiima.

## Perėjimas į 3 seriją
- Filipe lieka V aukšte su krepšiu ir virve, lifto durys už nugaros. Vienintelis kelias žemyn – langas. **Pam langai tamsūs**, todėl jų užsidegimas yra 3 serijos pradžia.
- 3 serijos pirmame kadre virvė jau turi būti pririšta prie Pam stalo: 2 serijoje rišimo nerodome.
- Paskutinis vaizdas: auksinis ovalas ir lūpos. Pirmas 3 serijos vaizdas turėtų būti geltono puodelio kraštas prie Pam lūpų: ovalas į ovalą, lūpos į lūpas.
- „Perfetto.“ → „Perfect.“: tas pats žodis, du žmonės, nė vienas kito nemato.
- Žiūrint ratu: po „Perfect.“ vėl krenta krepšys. Tai tik šuolis, ne tikra kilpa.

## 3 silpniausios vietos
1. **Pirma sekundė telefone smulki** (langas apie 57 px, kai kadras 360 px). Taisymas: visas namas tamsus, šviečia vienas langas ir liftas, didelis burbulas po Cainu, krepšys juda nuo 0,0 s. Jei vis tiek neskaitoma, krepšį didinti, ne kamerą artinti.
2. **Vale be garso.** Delnas gali atrodyti kaip pasisveikinimas. Taisymas: Filipe pirmas išskečia rankas, tada delnas ir „Not impressed.“; delnas juda vieną kartą, nemojuoja.
3. **Veidrodyje gali pasirodyti, kad Ruby jį pamatė.** R11 žvilgsnis nukreiptas į šoną. Taisymas: akys visą laiką prie lūpų, „Perfect.“ tik tada, kai lango jau nebėra. Reikia vieno piešinio: R11 prisimerkusi.

## Ką pakeičiau
- Cain sako „Guard this.“ iš lifto durų, ne iš kambario: lange su robotu dviem per ankšta. Cain 09 nenaudoju: ten krepšys dedamas ant žemės, o pas mus ant stalo.
- Cain ir Filipe abu visu ūgiu ir vienu masteliu. Ankstesniame bandyme Cain iki juosmens buvo dvigubai didesnis už Filipe.
- V aukšto kambariams pridėjau šiltą šviesą: jų naktiniai langai atrodė kaip neuždegti.
- Lifto durys į butą (IV ir V) ir virvės ritinys ant grindų nupiešti kodu. Ritinys yra naujas rekvizitas, jį reikia patvirtinti.
- Kadrai netikrinti su pašaliniais žiūrovais.

---

# 3 serija „One Sip“: gagų lentelė (v2, patvirtinta 17:19)

**Idėja vienu sakiniu:** Pam nori vieno gurkšnio, bet jos stalas ir vagis pririšti prie tos pačios virvės: kai jis leidžiasi, kava nuvažiuoja; kai ji atsitraukia stalą, jis pakyla.

**Ar Pam matė vagį?** Ne. 2 serijos gale jos langas dar tamsus. Ji įeina su puodeliu, kai virvė jau pririšta. Virvę pastebi tik 8 eilutėje. Žiūrovas žino daugiau už ją.

**Kameros vietos yra trys:** A – namo kampas iš arti, viršutinis aukštas atviras (svertas viename kadre); B – visas namas; C – vienas intarpas, jo akimis aukštyn virve.

| nr | s | kas vyksta | kur | žodžiai | piešiniai |
|---|---|---|---|---|---|
| 1 | 0–1,5 | Puodelis stovi ant stalo su virve, Pam jau tiesia į jį ranką. Stalas trūkteli į kairę, puodelis nutolsta. Lauke ant tos pačios virvės kabo Filipe. | A, Pam | „One sip.“ | yra: Pam 03 |
| 2 | 1,5–4 | Visas namas: patenkintas Filipe leidžiasi, po juo krepšys YES. Dega tik Pam ir Vale. | B, lauke | „Perfetto.“ | yra |
| 3 | 4–6 | Ji tiesiasi dar kartą. Stalas su kava nučiuožia iki lango, ranka lieka ore. Jis tiek pat nusmunka. | A, Pam | – | yra: Pam 03 (apversta) |
| 4 | 6–8 | Ji abiem rankomis prisitraukia stalą. Jis šauna aukštyn. | A, Pam | „Basta!“ | yra: Pam 05 be virvės |
| 5 | 8–9,5 | Ji tik atleidžia rankas – stalas vėl nuvažiuoja, jis nukrenta iki Vale aukšto. | B, Pam | – | yra: Pam 07 |
| 6 | 9,5–11 | Visi pavargę. Vale pakelia savo puodelį ir ramiai geria. Jam pavyksta, Pam – ne. | B, Vale | – | yra; puodelis prie lūpų – trūksta |
| 7 | 11–13,5 | Pam traukia iš visų jėgų, jis užlekia iki pat palangės. | B, Pam | – | yra: Pam 05 |
| 8 | 13,5–16,5 | Stalas trenkiasi į langą. Ji nueina paskui puodelį, atsistoja už stalo ir randa virvę. | A, Pam | – | yra: Pam 10 (prieš tai 09) |
| 9 | 16,5–18,5 | Jo akimis: lange Pam su žirklėmis. Jis maldauja „gana“. | C | „Basta!“ | yra: Pam 11 |
| 10 | 18,5–20 | Ji sutinka ir perkerpa. | C | „Okay.“ + SNIP | yra: Pam 12 |
| 11 | 20–23 | Virvė perkirpta, bet jis dar kabo ore ir žiūri į jos galą. Ji žiūri žemyn, kava už jos be priežiūros. Stop. | A, lauke | – | yra: Pam 13 |

**Trukmė:** 23 s.

**Kas auga:** kritimas (pusė aukšto → iki Vale → iki galo), jos jėga (ranka → abi rankos → visu kūnu → žirklės), puodelis vis arčiau mazgo.

## Pabaiga
„Basta!“ – „Okay.“ – SNIP – jis kabo ore. Žodis „gana“ pats sukelia kirpimą. 4 serija prasideda nuo to paties kabančio Filipe. Kava lieka viena, todėl 4 serijoje ją geria Donas.

## Trys silpniausios vietos
1. **Visame name stalas mažas.** Todėl taisyklė pirmiausia parodoma iš arti (1, 3, 4), o namas rodo tik atstumą.
2. **Pam nupiešta tik iki klubų.** Ji visada stovi už prekystalio arba už stalo, o perėjimas nuo vieno prie kito (8 eilutė) paslepiamas kirpimu iš visame name rodomo plano.
3. **Kartojimas (žemyn–aukštyn du kartus) gali pabosti.** Antras kartas turi kitą planą, didesnį kritimą ir Vale gurkšnį. Jei bandyme nuobodu, 7 eilutę trumpinti iki 1,5 s.

## Suderinti su kitomis serijomis
- 2 serija: gale neturi degti Pam langas; krepšys ir virvė eina pro kairį šoninį langą.
- 4 serija: pirmas kadras – kabantis Filipe su nukirptu virvės galu; Donas geria iš **geltono** puodelio (dabar jo piešinyje baltas).
- Vale „Obviously.“ palikta 4 serijai, čia jis tyli.
- Anksčiau sakyta, kad Pam įeina ir pamato vagystę. Čia ji ją supranta tik 8 eilutėje. Tai reikia patvirtinti.

Kadrai: 01=1, 02=2, 03=3, 04=4, 05=5–6, 06=7, 07=8, 08=9–10, 09B=11.

---

# 4 serija „Going Down“: juokų lentelė

**Idėja vienu sakiniu:** Filipe krenta pro tuos pačius kaimynus, kiekvienas langas jį trumpam sulaiko, bet jis vėl krenta iš mandagumo, tuštybės ar baimės, o krepšys po to tą patį kelią nulekia per sekundę.

**Kodėl laikas išsitempia:** vieno ilgo kritimo nėra, yra penki trumpi (po 0,2–0,3 s). Tarp jų jį laiko Cain ranka, Vale, tyrėjo ir Otto palangės. Atviri langai kairėje name jau yra.

| nr | s | kas vyksta | kur | žodžiai | piešinys: yra / trūksta |
|---|---|---|---|---|---|
| 1 | 0–1,2 | Kaip 3 serijos pabaigoje: Filipe akimirką kabo ore su nukirpta virve. Krepšys po juo nutupia ant Cain palangės | Pam langas, lauke kairėje | – (garsas: kirpt) | yra: Pam 12, `krenta` 2, krepšys |
| 2 | 1,2–4,0 | Užsidega Cain. Jis pagauna Filipe už rankos: išgelbėjo! Papurto ir paleidžia, nes rankos paspaudimas baigtas. Savo krepšio po ranka nemato. 2 serijoje lygiai taip pasveikino lifte | Cain šoninis langas | „Vote Cain!“ | yra: Cain 05, `krenta` 4 |
| 3 | 4,0–4,5 | Užsidega sūnus: žaidžia, nieko nepastebėjo | 4 aukšto vidurys (naujas langas) | – | yra |
| 4 | 4,5–6,6 | Filipe nutupia ant Vale palangės. Vale laiko iškeltą delną: „palauk, įrašinėju“. Filipe mandagiai laukia | Vale palangė ir langas | – | yra: `reakcijos` 10, Vale su delnu |
| 5 | 6,6–7,8 | Palangė nulūžta, jis krenta. Vale į mikrofoną, neatsisukęs (2 serijoje buvo „Not impressed.“) | Vale langas | „Obviously.“ | yra |
| 6 | 7,8–10,8 | Ant tyrėjo palangės Filipe pamato save televizoriuje: LIVE. Pasitaiso plaukus ir nuslysta. Televizoriuje tuo pat metu tas pats | tyrėjo palangė, fotelis, TV | – | yra: `reakcijos` 15, tyrėjas 3 |
| 7 | 10,8–11,3 | Tyrėjas atsisuka į langą: tuščia. Ir televizoriuje tuščia | tyrėjo langas | – | yra: tyrėjas 4 |
| 8 | 11,3–13,0 | Otto palangė: iki žemės vienas žingsnis, saugu. Otto pakelia grąžtą. Filipe nušoka PATS (2 serijoje buvo „First tooth free!“) | Otto palangė ir langas | „Open wide!“ | yra: `reakcijos` 5, Otto su grąžtu; trūksta: šuolis kairėn |
| 9 | 13,0–14,0 | Bum: Dono automobilio dangtis įlinksta. Nuo smūgio užsidega paciento batai, robotas prie tuščio stalo, Vale svetainė | dangtis, tada namas | – | yra: `krenta` 7, `dent_car` (`st/x_smugis.png`) |
| 10 | 14,0–15,3 | Pam atsisuka į kavą: puodelio nėra. Užsidega Donas: ramiai geria iš jos geltono puodelio. Cain nuo triukšmo užsidaro langą | Pam, Donas (naujas langas), Cain | – | yra: Pam 14, Donas; trūksta: Cain uždaro langą (galima ir be jo: juda tik varčia) |
| 11 | 15,3–16,6 | Varčia nustumia krepšį nuo palangės. Jis lekia žemyn be sustojimo. Cain griebiasi už galvos. Užsidega Suzan prie puodo, išsigandusi | kairė namo pusė, Cain, Suzan (naujas langas) | – | yra: Cain 12, Suzan 03 |
| 12 | 16,6–18,8 | Vienintelis stambus kadras: Filipe ant dangčio sveikas, pamojuoja. Ant jo krenta krepšys | dangtis | „Perfetto.“ | yra: `krenta` 15 |
| 13 | 18,8–22,4 | Ruby tiesiogiai, nieko nematė. Burbulas dingsta, už jos atsidaro durys: išeina tyrėjas, jo fotelis tuščias | gatvė, durys | „Nothing ever happens here.“ | yra: Ruby 5, tyrėjas 13 |

**Iš viso:** 22,4 s, 10 žodžių.

**Kas auga:** vis juokingesnė kritimo priežastis: nukirpo, paleido, nulūžo, nuslydo, nušoko pats. Kartu šviesėja namas: nuo dviejų langų iki visų.

**Kuo skiriasi nuo 2 serijos:** ten liftas tolygiai kyla dešinėje. Čia trūkčiojama kairėje: kritimas, sustojimas, tyla. Pabaigoje tas pats kelias nulekiamas per sekundę.

**Jungtys**
- Iš 3 serijos (`09B`): ta pati Pam su žirklėmis, pilnas geltonas puodelis, nukirpta virvė, krepšys ties Cain palange. 3 serijos keisti nereikia.
- Į 5 seriją: paskutinis vaizdas yra visas šviečiantis namas, Filipe su krepšiu ant dangčio ir tyrėjas tarpduryje. 5 serija prasideda jam jau priėjus: „Who saw this?“

## Trys silpniausios vietos ir ką daryti
1. **Televizorius telefone mažas** (apie 32 iš 360 taškų pločio). Filipe padarytas beveik per visą ekraną, abu stovi ta pačia poza. Jei nebylus bandymas nepavyks, palikti tik plaukų taisymą ir slydimą: juokas veikia ir be TV.
2. **Rankos paspaudimas smulkus**, gali atrodyti kaip prasilenkimas. Ranką laikyti bent 1,5 s ramiai, tada du aiškūs papurtymai, tada paleidimas.
3. **10–11 eilutės tankios:** per 2,6 s puodelis, langas ir krepšys. Jei nespėjama, trumpinti Doną: jo langas tada užsidega kartu su visais 9 eilutėje. Cain lango trumpinti negalima, nes be jo krepšys neturi dėl ko kristi.

## Ką pakeičiau
- Krepšys nebekrenta kartu su Filipe. Jį numeta pats Cain, todėl 5 serijos „Not mine!“ stipresnis: jis matė, kas krito.
- Cain ranka ištiesiama vieną kartą. Krepšys pro jį praskrenda, kai langas jau uždarytas.
- Otto juokas paverstas šuoliu savo noru.

## Suderinti su kitomis serijomis
- Ant dangčio Filipe čia mažesnis (0,44) negu 5 serijoje (0,72), skiriasi ir automobilio vieta. Reikia vieno dydžio.
- Krepšiui pridėtas šviesus kraštas: tamsiai žalias nakties danguje dingsta. Siūlau visose serijose.

---

# 5 serija „Not Mine“: gegų lentelė (28 s)

**Idėja vienu sakiniu:** tyrėjas klausia viso namo, kas matė ir kieno krepšys, langai vienas po kito gęsta su vis kitu pasiteisinimu, o vagis visą laiką sėdi jam už nugaros su krepšiu ant kelių ir kelia ranką.

| Nr | s | Kas vyksta | Kur | Žodžiai | Piešinys |
|---|---|---|---|---|---|
| 1 | 0–1,8 | Šviečia visas namas. Filipe sėdi ant įlenkto kapoto su krepšiu ir iškart kelia ranką. Tyrėjas jo nemato. | gatvė | „Who saw this?“ | yra |
| 2 | 1,8–3,0 | Tyrėjas atsisuka į namą. Klakt: visi tušti kambariai ir liftas užgęsta kartu. | visas namas | – | yra (pozos iš priekio ir nugaros) |
| 3 | 3,0–5,2 | Otto palenda po savo paciento antklode. Kyšo dvi poros batų. Tamsu. | 1 a., kėdė | „Patient.“ | yra galva, batai piešti kodu; **trūksta:** Otto guli |
| 4 | 5,2–7,2 | Vale, kuris gyvena iš kalbėjimo, pats paspaudžia jungiklį. | 3 a., vidurys | „No comment.“ | yra (poza su jungikliu) |
| 5 | 7,2–9,0 | Donas mano, kad klausia apie puodelį. Atiduoda jį Pam ir rodo į ją pirštu. Dono langas užgęsta. | 5 a., vidurys ir kairė | – | yra: Pam sukryžiavusi rankas (14), tada su puodeliu (08); **trūksta:** Donas tiesia puodelį |
| 6 | 9,0–11,2 | Pam kelia puodelį prie lūpų, ir robotas išjungia jai šviesą. Užgęsta ir pats. | 5 a. | „Zero witnesses.“ | yra: Pam 08, prie lūpų 02 |
| 7 | 11,2–12,8 | Tamsoje puodelis apvirsta ant palangės. Kava krenta tuo pačiu keliu kaip Filipe ir užpila krepšį. Jis nuleidžia ranką. | šoninis langas, kapotas | – | kava ir puodelis piešti kodu |
| 8 | 12,8–15,2 | Antras klausimas. Sūnus išjungia šviesą, bet jo veidas toliau šviečia mėlynai nuo žaidimo. Po 0,8 s užgęsta ir žaidimas. | 4 a., vidurys | „Whose is this?“ / „I'm asleep.“ | yra |
| 9 | 15,2–16,8 | Suzan užverčia akis, pasako ir užgesina. Cainas jau žiūri į ją. | 4 a., dešinė | „Ask him.“ | yra: Suzan 05, tada 06; Cainas 16 |
| 10 | 16,8–19,2 | Cainas skėsteli tuščiais delnais. Šviesa užgęsta. Po pusės sekundės jis tamsoje persisveria pro šoninį langą ir tiesia ranką prie krepšio. Taip ir sustingsta. | 4 a., kairė | „Not mine!“ | yra: Cainas 13, tada 05 |
| 11 | 19,2–21,6 | Tamsiame name šviečia vienas langas: paties tyrėjo televizorius, jame jis pats. Jis išsitraukia pultelį ir užgesina. Jis irgi nieko nematė. | 2 a., dešinė | – | poza per smulki, pultelis pieštas kodu; **trūksta:** tyrėjas su pulteliu, 900 px |
| 12 | 21,6–24,6 | Vienintelis stambus kadras, kameros vaizdas: nuo kavos lipdukas YES. atsiklijuoja, po juo auksinis liūtas. Niekas nieko nesako. | krepšys | – | krepšys ir liūtas yra, lipdukas pieštas kodu |
| 13 | 24,6–28,0 | Dad klube mato tą patį vaizdą per televizorių. Nejuda, nesišypso. Lenta virš jo apsiverčia iš CLOSED į OPEN. | klubas | „We're open.“ | yra (Dad, klubas, lenta); televizorius pieštas kodu |

**Iš viso:** 28 s, 9 replikos, ilgiausia trys žodžiai.

## Kas auga
- **Tamsa:** 14 šviečiančių langų, tada 10, tada 2, tada 1, tada 0.
- **Kaltė:** svetimas (Otto), įžymybė (Vale), biuras, šeima, savininkas, pats tyrėjas.
- **Šviesa kaskart gęsta kitaip:** antklodė, jungiklis, puodelis, robotas, žaidimas, žmona, ranka, pultelis.
- **Vienas juokas per visą seriją:** vagis kelia ranką, niekas nežiūri. Ruby irgi nieko nepastebi.

## Ciklas
„We're open.“ atsako į 1 serijos klausimą „Are you open?“. 1 serijos pirmame kadre Filipe jau kabo klube ant virvės: „...Per favore?“. Lenta OPEN yra ta pati, kuri 1 serijoje maždaug 1,6 s apsiverčia į CLOSED. Jungiant kartu antros lentos piešti nereikia.

## Kuo skiriasi nuo patvirtinto aprašo (reikia Tomo žodžio)
1. Krepšį laiko Filipe, ne tyrėjas. Tyrėjo pozoje yra kitas, mažas maišelis, o taip juokas suprantamas be garso.
2. Lipduką atklijuoja Pam kava. Anksčiau jis nusiklijavo be priežasties.
3. Paskutinis užgęsta ne Caino, o paties tyrėjo langas.

## Silpniausios vietos
1. **Otto po antklode** telefone smulkus, galva pasukta nepatogiai. Taisymas: viena nupiešta poza, gulintis Otto su veidrodėliu ir šypsena. Jei ir tada neaišku, jis tiesiog nuleidžia žaliuzes su užrašu CLOSED.
2. **Dono puodelis** be žodžių gali likti nepastebėtas. Taisymas: puodelis geltonas ir didesnis, kol jis pereina, niekas kitas nejuda. Jei nesuprantama, po Dono pirštu dedam „Hers.“
3. **Daug gegų iš eilės:** 3–19 s gali virsti sąrašu. Taisymas: tempas greitėja (2,2 s, vėliau 1,6 s). Jei reikia trumpinti, pirmas krenta Vale: su juo jau yra gegai 2 ir 4 serijose.

## Kadrai
`kadrai.png`: 1 = eil. 1, 2 = 3, 3 = 4, 4 = 5, 5 = 6–7, 6 = 8, 7 = 10, 8 = 10 pabaiga ir 11, 9 = 12, 10 = 13. Atskirai `st/06b.png` = eil. 9 (Suzan).
5 kadre robotas ir kava parodyti kartu, filme jie eina vienas po kito.
