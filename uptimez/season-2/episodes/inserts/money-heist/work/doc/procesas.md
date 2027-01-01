# Pinigų vagystė: matricinis procesas, 5 serijos

2027-01-01, 14:55. Pakeičia seną procesą. Siužetas ir patvirtinimai: `pinigu-vagyste-brief-v1.md`, skyrius „NAMAS 5×5“. Tomas: „tinka“ (17:19).

**Būsena 21:45.** Mr. Mustard patvirtintas. 2 serija: juodraštis v5, laukia pastabų. 4 serija: kadrai v4 priimti (auditas 8,6, GREENLIGHT), padarytas judantis juodraštis v1 su garsu (23,1 s, 540; `s4/gd_film.py`, `s4/gd_garsas.py`). „Safe?“ yra laikinas balsas. 3 ir 5 serijos: senos lentos, bus perdarytos pagal tas pačias taisykles.

## Pagrindinė mintis
Dirbam ne serija po serijos, o **sluoksnis po sluoksnio**: namas, lapai, balsai ir muzika padaromi vieną kartą visoms keturioms serijoms. Serijos tada tik surenkamos.

- **Rodom:** 1, 2, 3, 4, 5.
- **Darom:** 2 → 4 → 3 → 5. 2 ir 4 yra tas pats namas. 3 reikia Pam lapo ir 4 serijos pradžios (virvės nukirpimo). 5 naudoja viską.

## 1. Serijos × etapai
Ženklai: ✅ padaryta, ◐ dalis yra, ○ nepradėta.

| Etapas | 1 We're Closed | 2 Going Up | 4 Going Down | 3 One Sip | 5 Not Mine |
|---|---|---|---|---|---|
| A. Mintis, vienas sakinys | ✅ | ✅ | ✅ | ✅ | ✅ |
| B. Dekoracija | ✅ | ✅ | ✅ | ◐ Pam kambarys iš arti | ✅ |
| C. Veikėjų lapai | ✅ | ✅ | ✅ | ✅ | ◐ Otto guli |
| D. Gagų lentelė su sekundėmis | ✅ | ✅ | ✅ | ✅ | ✅ |
| E. Kadrai pagal naujas taisykles | ✅ | ✅ | ✅ v4 | ○ tik v1 | ○ tik v1 |
| F. Balsai | ✅ | ✅ | ○ | ○ | ○ („Me.“ apie 1 kreditą) |
| G. Juodraštis 540 | ✅ | ◐ v5 | ◐ v1 su garsu | ○ | ○ |
| H. Testas be garso ir patikros | ✅ | ○ | ○ | ○ | ○ |
| I. 1080, viršelis, tekstai, GitHub | ✅ | ○ | ○ | ○ | ○ |

## 2. Turtas × serijos (ką darom vieną kartą)
| Turtas | 2 | 3 | 4 | 5 | Būklė |
|---|---|---|---|---|---|
| Namas, 15 langų, liftas, šviesos (`H/going_up.py`) | ● | ● | ● | ● | yra |
| Penki aukštai plačiai, 25 kambariai | ○ | ● | ○ | ○ | yra |
| Filipe (apie 130 pozų) | ● | ● | ● | ● | yra |
| Tyrėjas Mr. Mustard, naujas charakteris: ūsai, pultelis dėkle, šlepetės, 16 pozų (`s4/lapas/fk_201–218`) | ● | | ● | ● | patvirtinta |
| Mr. Mustard, Tomo klipai (`s4/mustard/`): eina su lupa; valo pistoletą (kilpa); išsitraukia ir iššauna, nušoka kepurė | | | lupa, finalas | pistoletas | yra |
| Cain purto kabantį Filipe, uždaro langą, per vėlai (`fk_401–407`); Filipe krinta su virve, sėdi ant palangės, tiesia rankas, pagauna (`fk_501–508`) | | | ● | ● | yra |
| Otto visu ūgiu, 8 pozos (`fk_221–228`) | ● | | ● | ● | yra |
| Filipe išdaužia langą, pozuoja, šoka, nusileidžia, 8 (`fk_301–308`) | | | ● | | yra |
| Pam kerpa virvę stambiai, 3 (`s4/lapas/Pam_kerpa_3.png`) | | ● | ● | | yra |
| Cain ir Filipe spaudžia rankas, Tomo klipas (`s2/rankos/`) | ● | | | | yra |
| Filipe ant virvės ir virvės trūkimas: lapai `virve`, `virve_sonas`, `krenta` | | ● | ● | | yra, **naudoti tik juos** |
| Ruby, operatorius, Dono mašina sveika ir įlenkta | ● | ● | ● | ● | yra |
| Vale, Otto, robotas, sūnus, Donas | ● | | ● | ● | yra |
| Cain 16, Suzan 8 | ● | | ● | ● | yra |
| Cain sugauna ir paleidžia Filipe, 6 žingsniai (`s4/lapas/fk_101–109`) | | | ● | | yra |
| Filipe su krepšiu ir vagia, 16 (`s2/lapas/fk_1–18`) | ● | ● | | ● | yra |
| Filipe su virvės galu, sėdi, tvarkosi plaukus, šoka, apkabina krepšį, 8 (`s4/lapas/fk_111–118`) | | ● | ● | ● | yra |
| Pam, 16 | | ● | ● | ● | yra |
| Ruby veidrodėlis stambiai | ● | | | | yra |
| Stiklinės UPTIMEZ durys, tikra lifto kabina, robotas 75 % | ● | ● | ● | ● | yra |
| Dad | | | | ● | yra iš 1 serijos |
| Krepšys: YES, atsilupęs lipdukas, liūtas | ● | ● | ● | ● | YES yra, kitų būsenų reikia |

## 3. Etapai × kas daro × kada sustojam
| Nr. | Banga | Kas | Serijos | Tomo „tinka“ | Kaina |
|---|---|---|---|---|---|
| 1 | Lapai 1 ir 2 per Gemini, po vieną pavyzdį, trumpi promptai | Claude | 2–5 | vienas, lapams | 0 kreditų |
| 2 | Keturios gagų lentelės vienu metu: sekundės, žodžiai, kuris langas | Claude | 2–5 | **svarbiausias**, visoms iškart | 0 |
| 3 | Kadrai, po 10–12 | Claude | 2, 4, tada 3, 5 | kiekvienai serijai | 0 |
| 4 | Aklas testas be garso, du žiūrovai | Claude | kiekvienai | nereikia, tik rezultatas | 0 |
| 5 | Visi balsai vienu kartu | Runway | 2–5 | kaina ir „taip“ | pasakoma prieš |
| 6 | Juodraštis 540 su garsu | Claude | po vieną | kiekvienam | 0 |
| 7 | Pataisymai viena banga, patikros | Claude | po vieną | – | 0 |
| 8 | 1080, viršelis, tekstai, GitHub | Claude | po vieną | atskiras žodis | 0 |

Tomo sprendimų iš viso apie 15: lapai 1, lentelės 1, kadrai 4, balsai 1, juodraščiai 4, finalai 4.

## 4. Langai × serijos
| Aukštas | 2 Going Up | 3 One Sip | 4 Going Down | 5 Not Mine |
|---|---|---|---|---|
| 5 UPTIMEZ | robotas ir krepšys | Pam | Pam, Donas, robotas | užgęsta paskutinis |
| 4 Cain | Cain prie lifto | tamsu | Cain, sūnus, Suzan | užgęsta |
| 3 Vale | Vale | Vale, tik šviesa | Vale „Obviously.“ | užgęsta |
| 2 tyrėjas | fotelis, TV | tamsu | fotelis, TV | tuščias fotelis: jis gatvėje |
| 1 Otto | Otto | tamsu | Otto, pacientas | užgęsta |
| Eiga | užsidega iš apačios | du langai | šviečia visi | gęsta po vieną |

## 5. Jungtys: kuo baigiasi viena ir prasideda kita
| Iš | Paskutinis vaizdas | Į | Pirmas vaizdas |
|---|---|---|---|
| 1 | klubo kilpa | 2 | tamsus namas, šviečia robotas su krepšiu |
| 2 | Filipe su krepšiu, **be virvės** (veidrodėlis) | 3 | virvė jau pririšta prie Pam stalo; ją parodom pirmu kadru |
| 3 | čikšt | 4 | nukirpta virvė, Filipe krenta pro 5 aukštą |
| 4 | Filipe ant kapoto | 5 | tyrėjas: „Who saw this?“ |
| 5 | Dad: „We're open.“ | 1 | klubo durys |

Kiekviena serija turi veikti ir viena, be kitų.

## 6. Daiktų būsena
| Daiktas | 2 | 3 | 4 | 5 |
|---|---|---|---|---|
| Krepšys | ant stalo → Filipe | nuleistas ant Cain palangės (3 serijos gale) | stovi ant Cain palangės, kol Cain jį nustumia langu; pagauna Filipe | „Not mine!“, liūtas |
| Virvė | nėra (išimta 18:55) | pririšta prie Pam stalo | nukirpta: trumpas galas Pam rankoje, ilgas krinta su juo; ant palangės nieko nelieka | – |
| Mašina | sveika | sveika | kapotas įlenktas virš priekinio rato | įlenkta |
| Liftas | juda | stovi | stovi | – |
| Vale palangė | sveika | sveika | nulūžta | nulūžusi |
| Tyrėjo šoninis langas | sveikas | sveikas | išdaužtas | išdaužtas |
| Cain šoninis langas | atidarytas | atidarytas | užsidaro | vėl atidaro |

## 7. Taisyklės, kurios galioja visoms
- Juda tik vienas dalykas vienu metu; langas užsidega, kai prasideda jo gagas.
- Nauja poza kas antrą kadrą, kodas figūros nelenksto.
- Kamera: 2 ir 4 važiuoja su veikėju, 5 stovi.
- Šviečia tik tas langas, kuriame vyksta gagas; anksčiau uždegti prigesę.
- Ruby niekada nepamato, kas vyksta už nugaros, ir kadre yra tik savo pokštui.
- Burbulas ne mažesnis kaip 43 taškai, jo vieta tamsiame lange.
- Niekas nesako „Dad“ ar „club“; aukštų numerių ir atviro liūto nerodom iki 5 serijos.
- Viena pastabų banga serijai, tada pataisymai kartu.

### Ko išmokom iš „Going Up“
Prieš siunčiant kadrus, kiekvienai serijai pereinam šį sąrašą:
1. **Dekoracija pirma.** Liftą, duris ir langus palyginam iš arti su patvirtintu piešiniu nuo pirmo kadro.
2. **Daiktas rankoje ir susikabinusios rankos** yra vienas piešinys. Niekada neklijuojam krepšio ar antros rankos ant pozos.
3. **Proporcijos:** roboto galva kaip žmogaus, stalas iki šlaunies, krepšys vienodas ant stalo ir rankoje.
4. **Iš kur atėjo?** Kiekvienas įėjimas ir kiekvieno daikto kelias matomas.
5. **Kam daiktas?** Jei rekvizitas neturi darbo šioje serijoje, jis išimamas.
6. **Smulkus veiksmas** gauna priartinimą ir savo pozų lapą (vagystei reikėjo 8 pozų).
7. **Pirma ieškom,** ką jau turim: Tomo klipai, ankstesni filmai, lapai. Tik tada piešiam.
8. **Kelias be veiksmo** trumpinamas iki minimumo.
9. **Fizika tarp kadrų.** Kiekvienam daiktui: kur jis, kas jį laiko, kas pajudina, kur atsiduria. Vienas kirpimas = du galai. Kabantis žmogus kabo visu svoriu. Kas nusileido ant kapoto, lieka ant jo visuose kituose kadruose.

## 8. Rizikos
| Rizika | Kaip tikrinam |
|---|---|
| 2 ir 4 atrodo kaip ta pati serija | 4 atsidengia nauji langai, kita kryptis, kitas tempas; aklas testas abiem iš eilės |
| Langai telefone per maži | replika didelė, gagas siluetu, prireikus vienas priartinimas serijai |
| 3 serija be kritimo silpna | pirma lentelė, tik tada kadrai; baigtis turi būti čikšt, ne tušti žodžiai |
| 5 serijoje per daug žmonių | gatvėje ne daugiau kaip keturi, kiti languose |

## 9. Kas toliau
| Nr. | Kas | Kas daro |
|---|---|---|
| 1 | „Going Down“ juodraštis v1: „tinka“ arba pastabos | Tomas |
| 2 | „Going Up“ v5: peržiūra, tada testas be garso | Tomas, Claude |
| 3 | „Going Down“ „Safe?“ per Runway (apie 1 kreditą), jei Tomas pritaria | Claude |
| 4 | „One Sip“ kadrai v2, tada „Not Mine“ kadrai v2 | Claude |
| 5 | 1080, viršeliai, tekstai, GitHub po vieną seriją | Claude, atskiras Tomo žodis |

Atviras klausimas: kodėl Cain atneša krepšį. *Siūlymas* – po „The Official Photo“ išsigando ir grąžina jį Klientui.

## Priedas: Filipe atskiros pozos (Tomas, 2026-12-31)
| Nr. | Poza | Kur tinka |
|---|---|---|
| 01–03 | visraktis, spyna, praveria duris | 1 |
| 04 | sėlina, pirštas prie lūpų | 2 |
| 05 | eina su virvės ritiniu | 2, liftas |
| 06, 07 | riša ir įtempia virvę | 2 pabaiga arba 3 |
| 08 | leidžiasi virve | 3 |
| 09, 10 | praveria ir pakelia langą | 3 |
| 11, 12 | išdaužia langą | atsarga |
| 13–16 | startas, sprintas, atsigręžia, šuolis | atsarga |

Lapas „krenta ant mašinos“, 16 pozų: 4 serija (lapo mašinos nenaudojam, tik Filipe).
