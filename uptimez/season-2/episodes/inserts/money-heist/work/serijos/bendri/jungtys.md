# Jungtys, 1–5 serijos (v1)

2027-01-01. Tikrinta vaizduose, ne tekstuose. Kadrai ištraukti ffmpeg iš `We_Closed_1080_v3.mp4` (1), `Going_Up_juodrastis_v5.mp4` (2) ir `Going_Down_juodrastis_v1.mp4` (4). 3 ir 5 serijos dar nejuda, todėl paimti nauji kadrai `s3/v2/st` ir `s5/v2/st` (22:57). Paveikslas: `Jungtys_v1.png`, numeriai tie patys.

## Klaidos, sunkiausia pirma

| Nr | Kas | Serija, sekundė | Mažiausias taisymas (visi išbandyti, prieš ir po yra paveiksle; blokai yra faile `pataisymai_4.py`) |
|---|---|---|---|
| 1 | Ilgoji virvė dingsta iš Filipe rankų, kai Cain jį sugauna, ir niekur neatsiranda | 4 serija, 2,53 s | Virvė krenta toliau pusę sekundės: 2 blokas |
| 2 | Nupjautas virvės galas nupieštas dukart, atrodo kaip teptukas | 4 serija, 1,1–2,2 s (3 serijos 12 kadre jau pataisyta) | `hang()` (`s4/gd_v4.py`, 45 eilutė): 1 blokas |
| 3 | Du geltoni puodeliai viename kadre: Pam ant stalo ir Dono rankoje; ant Dono marškinių geltona dėmė | 4 serija, 15,7–16,7 ir 20,3–23,1 s | Donui jo paties baltas puodelis, viena eilutė: 3 blokas |
| 4 | Ant lipduko ne raidės, kai Filipe pagauna krepšį | 4 serija, 18,2–18,5 s | YES. ant pozos `fk_507`, už nykščio ir rankovės: 4 blokas |
| 5 | Palangės plonos ir trumpos; 3, 4 ir 5 serijose storos ir ilgos | 2 serija, 0,0–0,3, 22,4–23,0, 27,3–27,6 s | Trys eilutės fone: `pataisymai_2.py`, SILL |
| 6 | Pam puodelis kampuotas, 3 serijoje apvalus | 4 serija, 1,1–6,3 ir 15,7–23,1 s (3 serijos 12 kadre jau pataisyta) | 3 serijos puodelis į `b.cup`: 5 blokas |
| 7 | Mr. Vale puodelis kiauras, pro jį matyti siena; 3 serijoje baltas | 2 serija, 9,1–9,7 s | Puodelis grąžintas iš to paties piešinio, viena eilutė: `pataisymai_2.py`, MUG |
| 8 | Automobilio žibintai (signalizacija) mirksi iki paskutinio 4 serijos kadro, 5 serijoje nebe | 4 serija, 15,4–23,1 s; 5 serija, 1, 2 kadrai | Animuojant mirksėti iki šūvio (6,8 s): `lamp()` iš `gd_film.py` po `carin(s)`, vieta sutampa |

**Palikti, taisyti nereikia:**

| Nr | Kas | Serija, sekundė | Kodėl |
|---|---|---|---|
| 9 | Gatvės žibinto 4 serijoje nėra, 5 serijoje jis priekyje | 4 serija, 19,9–23,1 s; 5 serija, 1 kadras | Toje vietoje stovėjo operatorius, 5 serijos kadras arčiau |
| 10 | Gatvė be Ruby ir operatoriaus, nors televizoriuje tuo metu LIVE | 4 serija, 15,7–16,5 s | Ruby rodoma tik jos pokštui |
| 11 | Mr. Mustard dėkle televizoriaus pultelis; paskui dėklas tuščias, rankoje pistoletas | 4 serija, 23,0 s; 5 serija, 1 kadras | Dėklas smulkus, 270 taškų plotyje nematyti |
| 12 | Televizorius ant kortų stalo, 1 serijoje jo nėra | 5 serija, 12 kadras | Reikalingas pabaigos pokštui |
| 13 | Burbulai stačiakampiai ir smulkesni, kitose serijose suapvalinti | 1 serija | 1 serija baigta |

## Kiekviena jungtis

### 1 > 2, We're Closed > Going Up
| Kas | Serija, sekundė | Būklė | Taisymas |
|---|---|---|---|
| Filipe: baltas kostiumas, juodi marškiniai, grandinėlė, bordo nosinaitė, juodi batai | 1: 23,95 s; 2: 3,2 s | OK | – |
| Virvė lieka 1 serijoje, jis įeina tuščiomis rankomis | 2: 3,2 s | OK | – |
| Krepšys YES. ateina iš Caino, ne iš Filipe | 2: 0,0 s | OK | – |
| Naktis | 2: 0,0 s | OK | – |
| Burbulai | 1 ir 2 | 13 | palikti |

### 2 > 3, Going Up > One Sip
| Kas | Serija, sekundė | Būklė | Taisymas |
|---|---|---|---|
| Krepšys YES. jo rankoje, paskui jis pats pastato jį ant Caino palangės | 2: 21,2–22,5 s; 3: 2 kadras | OK | – |
| Virvės 2 serijoje nėra; 3 serijoje nuo pirmo kadro pririšta prie Pam stalo | 3: 1 kadras | OK, sutarta | – |
| Žirklės nuo pradžios guli ant jos stalo | 3: 1 kadras | OK | – |
| Palangės | 2: 22,45 s; 3: 2 kadras | **klaida 5** | SILL |
| Šoniniai langai atviri, Caino raudona užuolaida ta pati, Pam palangė plona abiejose | 2: 22,45 s; 3: 1–3 kadrai | OK | – |
| Šviesa: 2 serijos gale Pam langas tamsus, 3 serija prasideda jame; kiti langai užgęsta | 2: 22,45 s; 3: 1 kadras | OK, taisyklė: šviečia tik veiksmas | – |
| Mr. Vale puodelis | 2: 9,1–9,7 s; 3: 4, 5 kadrai | **klaida 7** | MUG |
| Dydžiai: krepšys ant roboto stalo 61, ant palangės 78 vienetai; Filipe 156, 4 serijoje 174 | 2 ir 3, 4 | skiriasi, bet šalia nematyti | netaisyti |

### 3 > 4, One Sip > Going Down
| Kas | Serija, sekundė | Būklė | Taisymas |
|---|---|---|---|
| Žirklės jos dešinėje rankoje (žiūrovui kairėje) | 3: 10, 11 kadrai; 4: 0,0 s | OK | – |
| Trumpas virvės galas kairiame kumštyje (mazgas atrištas jau 8 kadre) | 3: 10, 11 kadrai; 4: 0,0 s | OK | – |
| Ilgosios virvės galas virš Filipe | 3: 12 kadras OK; 4: 1,1 s | **klaida 2** | 1 blokas |
| Virvės ilgis žemiau jo rankų: 9 kadre bent 220 vienetų, paskui 150 | 3: 9, 12 kadrai; 4: 1,1 s | skiriasi | palikti: tarp jų du stambūs kadrai |
| Krepšys YES. ant Caino palangės | 3: 12 kadras; 4: 1,1 s | OK | – |
| Pam puodelis ant stalo dešinėje (ten nušoko 6 kadre) | 3: 12 kadras OK; 4: 1,1 s | vieta OK, forma **klaida 6** | 5 blokas |
| Šviečia Pam, vidurinis Vale langas prigesęs | 3: 12 kadras; 4: 1,1 s | OK | – |
| Kirpimas parodytas dukart | 3: 11 kadras; 4: 0,46 s | OK: kiekviena serija veikia ir viena | – |

### 4 > 5, Going Down > Not Mine
| Kas | Serija, sekundė | Būklė | Taisymas |
|---|---|---|---|
| Filipe sėdi ant kapoto ta pačia poza, apkabinęs krepšį | 4: 23,05 s; 5: 1 kadras | OK | – |
| Krepšys YES. sausas, aplietas tik 7 kadre | 5: 1, 6, 7 kadrai | OK | – |
| Automobilis: kapotas įlenktas nuo 14,92 s | 4: 23,05 s; 5: 1 kadras | OK | – |
| Automobilio žibintai | 4: 23,05 s; 5: 1, 2 kadrai | **klaida 8** | `lamp()` |
| Tyrėjo langas išdaužtas nuo 7,34 s, Vale palangė kabo nuo 6,96 s | 5: 1 ir 10 kadrai | OK | – |
| Caino langas uždarytas 17,4 s; atsidaro tik kai jis siekia krepšio | 5: 6, 10 kadrai | OK | – |
| Pam 4 serijos gale laiko žirkles, 5 serijoje jau puodelį | 4: 23,05 s; 5: 6 kadras | OK | – |
| Du geltoni puodeliai | 4: 15,7–16,7, 20,3–23,1 s | **klaida 3** | 3 blokas |
| Mr. Mustard: garstyčių striukė, ženklelis, kepurė, šlepetės. Kepurė nuo šūvio pašoka, paskui vėl ant galvos | 2: 8,4 s; 4: 8,6 s; 5: 1, 5, 7 kadrai | OK | – |
| Gatvės žibintas, Ruby, dėklas | 4 ir 5 | 9, 10, 11 | palikti |

### 5 > 1, Not Mine > We're Closed
| Kas | Serija, sekundė | Būklė | Taisymas |
|---|---|---|---|
| Lenta OPEN ta pati; 1 serijoje 1,3–1,5 s dar OPEN, 1,6 s apsiverčia į CLOSED | 5: 12 kadras; 1: 1,4 s | OK, ratas susijungia | – |
| Šeimininkas: bordo švarkas, grandinėlė, žiedas, auksinė nosinaitė, nesišypso | 5: 12 kadras; 1: 12,9 s | OK | – |
| Stalas, žetonai, buteliai, tapetai, raudonos kortų nugarėlės | 5: 12 kadras; 1: 1,4 ir 12,9 s | OK | – |
| Vieta: 1 serijoje lenta kabo virš baro, o jis sėdi prieš lentynas; 5 serijoje lenta, stalas ir jis viename vaizde | 5: 12 kadras; 1: 1,4 ir 12,9 s | skiriasi | palikti: pabaiga telpa į vieną kadrą |
| Televizorius | 5: 12 kadras | 12 | palikti |

## Kaip įdėti
- Pažiūrėti nieko nekeičiant: `. /tmp/cv/env.sh; OW=540 python3 bendri/pataisymai_2.py OUT.mkv 0-30` (taip pat `pataisymai_4.py`). Komandos kaip `film.py` ir `gd_film.py`.
- Visam laikui: 4 serijos blokus perkelti į `s4/gd_film.py` prieš `if __name__`, 2 serijos eilutes į `s2/film.py` (vieta parašyta failo pradžioje).
- 5 serijos žibintai (8): kai bus animuojama; `s5` failai dabar nepaliesti.
- 3 serijos 10–12 kadrai jau imami iš `pataisymai_4.py`. Kol 4 serijoje 1 ir 5 blokų nėra, tarp 3 ir 4 serijos virvės galas ir puodelis nesutampa.

Patikrinta visa: su taisymais sugeneruoti visi 2 serijos kadrai (828) ir visi 4 serijos kadrai (693), klaidų nebuvo. Palyginus su juodraščiais, pakito tik lentelėje nurodytos vietos ir sekundės.

## Bandyta ir atmesta
4 serija, 1,1–4,7 s: kadro krašte matyti tik pilka Mr. Vale ranka. Ją nuėmus, jis 4,98 s atsiranda staiga, todėl palikti.

## Ko dar negalima patikrinti
3 ir 5 serijų judesio. Kai bus juodraščiai, dar kartą sulyginti jų pirmą ir paskutinį kadrą.
