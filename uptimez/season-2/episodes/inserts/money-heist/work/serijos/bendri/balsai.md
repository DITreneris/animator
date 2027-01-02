# Balsai, 2–5 serijos (v1)

2027-01-01. Kreditų neišleista. **Tikras** = Tomo parinktas personažo balsas (Kokoro, vietoje, 0 kreditų) arba Filipe įrašas iš Runway. **Laikinas** = kito žmogaus balsas, reikia pakeisti. Keliai nuo `/home/claude/ag/heist/`.

## Trumpai
- **Už kreditus trūksta dviejų žodžių, abu Filipe:** „Safe?“ (4 serija) ir „Me.“ (5 serija). Apie 1 kreditą kiekvienas, iš viso apie 2. „Me.“ Tomas pasirinko 17:50, „Safe?“ dar laukia jo žodžio.
- **Laikinas yra tik vienas įrašas:** „Safe?“ (dabar `im_nicola`, o tai Benny balsas).
- **Balso dar neturi du:** Mr. Mustard (jo „Shh!“ yra tik oro garsas) ir Caino sūnus.
- Visa kita pagaminama vietoje už 0 kreditų, kai Tomas patvirtins 3 ir 5 serijos kadrus.

## 2. Going Up (filmo sekundės, juodraštis v5)
| s | Eilutė | Kas | Failas | Būklė | Ko trūksta |
|---|---|---|---|---|---|
| 0,7 | Guard this. | Cain | `serijos/s2/balsai/guard.wav` | tikras (`am_michael`) | – |
| 7,7 | Shh! | Mr. Mustard | pagamintas `garsas.py` (oras); `shh.wav` nenaudojamas | tinka, balso nereikia | – |
| 9,8 | Not impressed. | Vale | `serijos/s2/balsai/vale.wav` | tikras (`bm_george`) | – |
| 12,8 | Vote Cain! | Cain | `serijos/s2/balsai/vote.wav` | tikras | – |
| 16,0 | Zero results. | robotas | `serijos/s2/balsai/zero.wav` | tikras (roboto B) | – |
| 21,2 | Perfetto. | Filipe | `ep1/voices/A1_perfetto.wav` | tikras, Runway | – |
| 25,7 | Perfect. | Ruby | `serijos/s2/balsai/ruby.wav` | tikras (`af_sarah`) | – |

## 3. One Sip (pagal naujus kadrus `s3/v2`, 4 replikos)
| Kadras, s | Eilutė | Kas | Failas | Būklė | Ko trūksta |
|---|---|---|---|---|---|
| 1, 0,0 | One sip. | Pam | nėra | – | pagaminti (`bf_emma`), 0 kreditų |
| 2, 1,3 | Perfetto. | Filipe | `ep1/voices/A7_perfetto_2.wav` (2 serijoje skamba `A1`) | tikras, Runway | – |
| 9, 12,8 | Basta! | Filipe | `ep1/voices/A6_basta.wav` | tikras, Runway | – |
| 10, 14,8 | Okay. | Pam | nėra | – | pagaminti (`bf_emma`), 0 kreditų |

Senos lentelės antro „Basta!“ naujuose kadruose nėra, todėl antro įrašo nereikia.

## 4. Going Down (filmo sekundės, juodraštis v1)
| s | Eilutė | Kas | Failas | Būklė | Ko trūksta |
|---|---|---|---|---|---|
| 3,2 ir 4,0 | Vote Cain! | Cain | `serijos/s4/balsai/vote.wav` | tikras | – |
| 5,5 | Safe? | Filipe | `serijos/s4/balsai/safe.wav` | **laikinas** (`im_nicola`, Benny) | Runway, apie 1 kreditą |
| 6,1 | Obviously. | Vale | `serijos/s4/balsai/obviously.wav` | tikras | – |
| 13,4 | Open wide! | Otto | `serijos/s4/balsai/open.wav` | tikras (`am_puck`, patikrinta: sutampa) | – |
| 18,7 | Perfetto. | Filipe | `ep1/voices/A7_perfetto_2.wav` | tikras, Runway | – |
| 20,7 | Nothing ever happens here. | Ruby | `serijos/s4/balsai/ruby.wav` | tikras | – |

## 5. Not Mine (pagal naujus kadrus `s5/v2`, 8 replikos)
| Kadras | Eilutė | Kas | Failas | Ko trūksta |
|---|---|---|---|---|
| 1 | Who saw this? | Mr. Mustard | nėra | balsas neparinktas: A `bm_lewis` 0,88 (žemas, pavargęs), B `am_adam` −1 pustonis; 0 kreditų |
| 2 | Me. | Filipe | nėra | Runway, apie 1 kreditą (sutarta, neįrašyta) |
| 3 | No comment. | Vale | nėra | pagaminti (`bm_george`), 0 kreditų |
| 4 | I'm asleep. | Caino sūnus | nėra | balsas neparinktas, vaiko balso neturime; *siūlymas*: `af_sky` arba `am_liam`, pakeltas 2–3 pustoniais, 0 kreditų |
| 7 | Whose is this? | Mr. Mustard | nėra | kaip 1 kadras |
| 8 | Ask him. | Suzan | nėra | pagaminti (`ef_dora`), 0 kreditų |
| 9 | Not mine! | Cain | nėra | pagaminti (`am_michael`), 0 kreditų |
| 12 | We're open. | klubo šeimininkas | nėra (`ep1/voices/dad_no.wav` yra tik „No.“) | pagaminti (Father B, `father_line` faile `uptimez/src/dh_voices.py`), 0 kreditų |

Iš senos lentelės nebeliko „Patient.“ (Otto) ir „Zero witnesses.“ (robotas): jų negaminti.

## Ką dar turim iš Filipe (Runway, tas pats balsas)
„Ciao!“ 0,7 s, „Are you open?“ 1,0 s, „And now?“ 0,9 s, „...Per favore?“ 1,2 s (`ep1/voices/A2`–`A5`), riksmai 12,5 s (`filipe_riksmai.wav`). 4 serijoje krisdamas jis tyli: *siūlymas* paimti riksmą iš šito failo, 0 kreditų.

Visos septynios 1 serijos eilutės buvo iškirptos iš vieno 7,7 s įrašo (`filipe_A.mp3`). *Siūlymas*: „Safe?“ ir „Me.“ įrašyti vienu užsakymu, kad balsas būtų vienodas; kainą parodyti Tomui prieš užsakant.
