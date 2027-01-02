# Penki agentai pinigų vagystei (v4)

2027-01-01, 21:36 Tomas: „mes vystom savo 5 filmus, iš kurių 1 jau padarytas, čia mūsų matrix concept ir process“. Būsena: **paruošta, nepaleista, laukia Tomo žodžio.** Pagrindinis procesas lieka `pinigu-vagyste-procesas-v1.md`; čia tik darbo pasidalijimas.

## Kur esam ir kiek kur namo
| Filmas | Būsena | Namas |
|---|---|---|
| 1 We're Closed | **baigtas** | nėra, klubas |
| 2 Going Up | juodraštis v5 su garsu | visas, kamera kyla su liftu |
| 4 Going Down | juodraštis v1 su garsu, kadrai priimti | visas, kamera krenta su Filipe |
| 3 One Sip | sena lenta v1 | **mažai**: *siūlymas* 2 platūs kadrai vietoj 4, kita iš arti prie Pam stalo |
| 5 Not Mine | sena lenta v1 | **fone**: stovi, langai tik gęsta; *siūlymas* veiksmas gatvėje iš arti, 4–5 langai vietoj 8, pabaiga klube |

Naujų kambarių ar namo vaizdų niekam nereikia.

## Agentai
| # | Agentas | Ką daro | Rezultatas, ties kuriuo sustoja |
|---|---|---|---|
| 1 | **One Sip** | sutrumpina gagų lentelę, sudeda 10–12 kadrų v2 | vienas kadrų lapas |
| 2 | **Not Mine** | parenka 4–5 langų gagus, naują pradžią su Mr. Mustard, 10–12 kadrų v2 | vienas kadrų lapas |
| 3 | **Going Up patikra** | testas be garso, judesio patikra, telefono zonos, garsumas | klaidų sąrašas su sekundėmis ir pataisymu; filmo nekeičia |
| 4 | **Going Down patikra** | tas pats | tas pats |
| 5 | **Bendri daiktai ir jungtys** | gatvės žibintas (sveikas ir užgesęs), krepšys su atsiklijuojančiu lipduku ir liūtu, daiktų būsena per visas 5 serijas, trūkstamų replikų sąrašas su kaina, viršelių ir tekstų juodraščiai 2–5 serijoms | daiktų lapas ir jungčių lentelė |

## Eiga
| Banga | Kas dirba kartu | Tada |
|---|---|---|
| 1 | 1, 2 ir 5 | Tomas mato abu kadrų lapus ir daiktų lapą |
| 2 | 3 ir 4 | klaidos sujungiamos su Tomo pastabomis, kiekvienas filmas taisomas vieną kartą |
| 3 | pagrindinis pokalbis | One Sip ir Not Mine juodraščiai 540, po vieną |
| 4 | pagrindinis pokalbis | 1080, viršeliai, tekstai, GitHub, po vieną, tik Tomo žodžiu |

Trys vienu metu, nes mašinoje 2 branduoliai ir 8 GB atminties. Agentų darbą pagrindinis pokalbis peržiūri prieš rodydamas Tomui.

## Ribos
- Kiekvienas dirba savo aplanke: `serijos/s3`, `serijos/s5`, `serijos/patikra_2`, `serijos/patikra_4`, `serijos/bendra`. Svetimų ir bendrų failų nekeičia.
- 1 ir 2 agentas patys žibinto ir krepšio nepiešia: palieka vietą, piešinį duoda 5.
- Be Runway, be commit ir push, be naršyklės. Trūkstami Gemini paveikslai surašomi į vieną sąrašą su skaičiumi.

## Kiekvieno užduotis
1. **One Sip.** Svertą parodyti iš arti (stalas į langą, Filipe žemyn). Pabaiga sutampa su Going Down pradžia: krepšys ant Cain palangės, virvės galas Pam kumštyje, žirklės toje pačioje rankoje. Storos palangės ir lango varčios kaip 2 ir 4 serijose.
2. **Not Mine.** Mr. Mustard valo pistoletą, šūvis į žibintą, kepurė pašoka, tušti langai užgęsta, niekas nenukenčia. „Who saw this?“ / „Me.“ Filipe laiko krepšį. Pam kava atklijuoja lipduką. Dad: „We're open.“ Namas po 4 serijos: palangė nulūžusi, langas išdaužtas, kapotas įlenktas.
3–4. **Patikros.** Du žiūrovai be garso, nežinantys siužeto; `tools/motion_gate.py` iš naujausio `main`; burbulai ir veidai telefono zonose; kiekviena klaida su kadru.
5. **Bendri daiktai.** Patikrinti matricos skyrių „Daiktų būsena“ tikruose kadruose, ne tekste.

## Visiems
1. Pirma skaito `money-heist/work/README.md`, `work/doc/procesas.md`, `work/doc/kadrai.md` ir jų taisykles.
2. Pirma biblioteka; eilutė „Biblioteka: patikrinau [kur], naudoju [ką]“.
3. Pirmas pokštas fizinis, iki 0:01. Jei nejuokinga, taip ir parašyti.
4. Kiekvienam daiktui: kur jis, kas laiko, kas pajudina, kur atsiduria. Vienas kirpimas = du galai.
5. Kadrus peržiūrėti dideliu ir telefono dydžiu prieš grąžinant.
6. Ruby tik savo pokštui ir nieko nepastebi. Niekas nesako „Dad“ ar „club“. Dad nesišypso. Pam kavos neišgeria. Liūtas tik Not Mine.
7. Ataskaita iki vieno puslapio: rezultatas, kas panaudota, ko trūksta, trys silpniausios vietos, iki dviejų klausimų.
