# F148 deel 1 — platformafhankelijkheid en de achtergehouden score (2026-11-30)

Alles hieronder is alleen-lezen gedaan. De registratie, de code van PR #645 en
de drie resultaatbestanden zijn niet gewijzigd (digest en checksums ongewijzigd).
De Linux-berekeningen draaiden op GitHub-runners via de analysetak
`analysis/642-platform`, die nooit gemerged wordt. De herberekening in CI staat
nog aan; de job `code` van PR #645 is dus nog rood.

## Kern

1. **De negatieve resultaten van deel 1 zijn platformonafhankelijk.** Op elk
   platform zakt C3 bij k = 0,0064, slagen alle andere controles, en wordt de
   hypothese over adaptieve selectie niet gesteund.
2. **Afzonderlijke sessies met kandidaat F4 zijn niet reproduceerbaar tussen
   platforms** (5 tot 6 % van alle sessies). Alle sessies zonder F4 zijn overal
   identiek.
3. **"Linux" is niet één platform.** GitHub-runners met verschillende processors
   geven onderling verschillende sessies. Referentiebestanden per
   besturingssysteem zijn daardoor niet stabiel.
4. **De achtergehouden score is voor 16 % van de scores slecht gesteld**, steeds
   bij F4. De code wijkt daar af van de geregistreerde formule; in 265 sessies
   staat "gezakt" waar de geregistreerde formule exact uitgerekend "geslaagd"
   geeft. Geen controle, einduitkomst of hypothese hangt daarvan af; de
   gerapporteerde slaagpercentages wel.

## Deel 1 — Platformafhankelijkheid

### Omgevingen

| | Mac (opname) | Linux x86, AVX-512 | Linux x86, EPYC 7763 | Linux arm64 |
|---|---|---|---|---|
| Processor | Apple arm64 | Intel Xeon 6975P-C / Platinum 8573C, AMD EPYC 9V74 | AMD EPYC 7763 | Neoverse-N2 |
| Python | 3.14.7 | 3.14.10 | 3.14.10 | 3.14.10 |
| NumPy / SciPy | 2.5.5 / 1.18.1 | 2.5.5 / 1.18.1 | 2.5.5 / 1.18.1 | 2.5.5 / 1.18.1 |
| BLAS/LAPACK | Apple Accelerate | OpenBLAS 0.3.34, kern SkylakeX | OpenBLAS 0.3.34, kern Haswell | OpenBLAS 0.3.34, kern neoversev2 |
| Threads | standaard (geen variabele gezet) | 4 | 4 | 4 |

Threads spelen geen rol: op de Mac en op Linux geeft één thread bit-identiek
hetzelfde als de standaard, over alle 1.880 sessies.

### Analyse A — Linux met de Mac-kalibratie, zelfde seeds

Linux x86 (AVX-512) tegenover de geregistreerde Mac-resultaten, 1.880 sessies
(1.680 met een uitkomst, 200 dekkingsproeven van C5):

| Maat | Uitkomst |
|---|---|
| Identieke sessies | 1.776 (94,5 %) |
| Andere einduitkomst of identificatie | 25 |
| Zelfde uitkomst, ander aantal metingen of andere restgroep | 35 (verschil −16 tot +17 metingen) |
| Alleen de achtergehouden score anders | 44 |
| Koppelingen van de bisectie | identiek |

De 25 gewijzigde einduitkomsten: 9 van "buiten de familie" naar "niet beslist",
7 andersom, 4 van "beslist F4" naar "buiten de familie", 3 andersom, 2 van
"niet beslist" naar "beslist F4". Geen enkele sessie beslist een ander lid.

Alle 104 afwijkingen liggen in C3 (11 van de 12 koppelingen), C7a en
vergelijking (b). U1, C1, C2a–e, C4, C5, C6a/b, C7b en de vergelijkingen (a),
(c), (d): 0 afwijkingen.

Linux arm64 tegenover de Mac: 1.759 identiek (93,6 %). Linux x86 tegenover
Linux arm64: 1.772 identiek (94,3 %).

### Analyse B — volledige herberekening op Linux met eigen kalibratie

Deze job kreeg toevallig een EPYC 7763 (kern Haswell), dus een ander
Linux-type dan analyse A.

| Maat | Uitkomst |
|---|---|
| Kalibratie | Bijna alle drempels gelijk tot op afronding. Eén verschilt wezenlijk: T(F4, F2) 18,33 → 19,00 (+3,7 %) |
| Koppelingen | +0,9 % (0,004204 → 0,004243; 0,005507 → 0,005557; 0,006995 → 0,007059) |
| Identieke sessies t.o.v. de Mac | 1.782 (94,8 %) |
| Identiek t.o.v. analyse A | 1.771 (94,2 %) |

### Impact op de geregistreerde controles en de hypothese

| | Mac (geregistreerd) | Linux A | Linux B |
|---|---|---|---|
| U1, C1, C2a–e, C4, C6a/b, C7a/b | geslaagd | geslaagd | geslaagd |
| C5 (dekking f0 / Q van 200) | 190 / 189 | 190 / 189 | 190 / 189 |
| C3, k = 0,0064 (beslist / F2 volstaat / buiten) | 32 / 2 / 6, **gezakt** | 31 / 2 / 7, **gezakt** | 31 / 2 / 7, **gezakt** |
| C3, overige koppelingen | geslaagd | geslaagd | geslaagd |
| Hypothese: S3 goedkoper / S1 goedkoper / gelijk | 10 / 19 / 11, p = 0,97 | 10 / 17 / 13, p = 0,94 | 11 / 18 / 11, p = 0,93 |
| Hypothese gesteund | nee | nee | nee |

De 40-seed-controles blijven wat ze waren: scenario-acceptatie, geen
schatting van een algemeen foutpercentage.

### Linux is niet uniform

Ik heb de CI-test zes keer afzonderlijk gedraaid. De runners vielen in twee
groepen:

| Runner | Gezakte reeksen in de CI-test |
|---|---|
| 4 × AVX-512 (Xeon 6975P-C, Platinum 8573C, EPYC 9V74) | 7, onderling identiek |
| 2 × EPYC 7763 | 6, onderling identiek, maar een andere verzameling |

De oorspronkelijke CI-fout van PR #645 kwam overeen met de EPYC 7763-groep.
Welke processor een job krijgt, bepaalt GitHub. Binnen één groep zijn de
uitkomsten wel stabiel.

### Oorzaak van de afwijkingen

De gesimuleerde ruwe metingen verschillen tussen platforms al in het negende
cijfer (grootste relatieve verschil 2,4·10⁻⁹), in elke sessie. In 94 % van de
sessies blijft dat zonder gevolg. Waar het wel doorwerkt, is de eerste
wezenlijke splitsing (Mac tegenover Linux x86, 104 sessies):

| Eerste splitsing | Aantal |
|---|---|
| Optimalisatie: de verfijning van de F4-fit eindigt elders | 66 |
| Adaptieve meetkeuze: een andere volgende meting terwijl alle fits tot 10⁻⁶ gelijk zijn | 38 |
| Beslisdrempels bij gelijke fits | 0 |
| Covariantie of score bij een gelijke ontwikkelfase | 0 |

De F2-fit is nooit de eerste splitsing. Het verschil in de achtergehouden score
(44 sessies) is steeds een gevolg van een F4-fit die in zijn onbepaalde
richtingen op een ander punt eindigt, niet van de scoreberekening zelf.

De zes bekende afwijkingen:

| Reeks, seed | Mac → Linux | Oorzaak |
|---|---|---|
| C3 k = 0,0014, seed 2 | score gezakt → geslaagd | F4-fit bij 4 metingen: zelfde χ² tot 6 cijfers, ander eindpunt (241 tegen 269 functie-evaluaties); daarna slecht gestelde score |
| C7a, seed 2 (AVX-512) en seed 1 (EPYC 7763) | score wisselt | zelfde mechanisme; F4 is hier de niet-gekozen kandidaat |
| C3 k = 0,0162, seed 2 | 5 → 22 metingen | F4-fit bij 4 metingen: χ² 3,24658 tegen 3,24657 |
| C3 k = 0,0220, seed 2 | 22 → 21 metingen | adaptieve meetkeuze bij meting 7 |
| Vergelijking (b) 0,5 T, S3, seed 1 | buiten de familie → beslist F4 | adaptieve meetkeuze bij meting 7 |
| C3 k = 0,0064, seed 1 | 21 → 22 metingen, alleen op EPYC 7763 | F4-fit bij 15 metingen: χ² 41,78 tegen 40,55 (23 tegen 65 evaluaties) |

Waarom de adaptieve keuze in 38 sessies als eerste splitst, heb ik niet verder
uitgezocht; de keuze rust op een eigen optimalisatie van de
onderscheidbaarheidsmaat.

Dit sluit aan op de eerdere bevinding: de geregistreerde F4-fit bereikt zijn
minimum niet betrouwbaar. De platformafhankelijkheid is daar een symptoom van,
geen apart probleem.

## Deel 2 — De achtergehouden score

Gemeten op de Mac, 18.416 scores in 1.680 sessies. Als referentie heb ik de
geregistreerde formule exact uitgerekend (breuken, geen afronding) uit dezelfde
invoer.

### Jouw zeven vragen

**1. Komt het door het expliciet vormen van JᵀJ?** Nee, niet in hoofdzaak. De
exacte uitkomst vanuit de opgeslagen JᵀJ en vanuit de Jacobiaan zelf verschillen
hoogstens 7,5·10⁻⁹ relatief. De Jacobiaan is zelf al slecht geconditioneerd
(conditiegetal 7·10⁵ tot 9·10⁹, mediaan 1,8·10⁹); kwadrateren brengt dat op
ongeveer 10¹⁸, voorbij dubbele precisie. Maar het verschil in uitkomst ontstaat
bij het oplossen, niet bij het vormen: de oplosser in de code (kleinste
kwadraten met standaardafkapping) laat een richting met relatieve singuliere
waarde rond 10⁻⁹ vallen. Dat komt neer op "geen onzekerheid" in die richting,
terwijl de formule er een enorme onzekerheid aan toekent.

**2. Kan de covariantie betrouwbaarder via SVD van de Jacobiaan?** SVD lost het
niet op, maar maakt het zichtbaar. Een SVD-variant gaf in de zwakke gevallen
hetzelfde getal als de code (275 van de 276 afwijkingen blijven). De waarde van
SVD is diagnostisch: ze levert per fit de zwakke richtingen en hun invloed op de
voorspelling, en daarmee een toetsbaar criterium voor "niet evalueerbaar".

**3. Structureel, praktisch of numeriek?**

| Soort | Aantal scores | Toelichting |
|---|---|---|
| Structureel niet-identificeerbaar (exact singulier) | 0 | De matrix is in exacte rekening altijd inverteerbaar; de pseudo-inverse-terugval van de fit wordt nooit geraakt |
| Praktisch niet-identificeerbaar (relatieve singuliere waarde 10⁻⁷ tot 10⁻¹³) | 2.976 (16 %), alle F4, in 372 sessies | F4 gefit op data die F2 al verklaart: de tweede resonantie en de koppeling liggen in de ontwikkelband niet vast. In 283 van de 372 fits staat een parameter op de rand van zijn bereik; de tweede resonantie ligt dan op 200 kHz, precies een achtergehouden frequentie |
| Zuiver precisieverlies (goed bepaald, toch afwijkend) | 0 wezenlijk | In de 15.440 gewone scores wijkt de code hoogstens 2,9·10⁻⁷ af van exact; geen enkele geslaagd/gezakt-wissel |

**4. Hoe vaak beïnvloeden de zwakke richtingen de voorspelling?** Van de 2.976
zwakke scores:

- in 345 (12 %) kan de zwakke richting binnen het parameterbereik de
  voorspelling meer dan één meetfout verschuiven;
- in 687 (23 %) is de voorspelonzekerheid meer dan tien keer de meetfout, zodat
  de score niets meer onderscheidt. Dat zit vrijwel geheel bij 170 kHz (301) en
  200 kHz (302).

**5. Moet een score "niet evalueerbaar" kunnen zijn?** Ja, dat is mijn oordeel.
In die 687 gevallen is geen van beide antwoorden zinvol:

- de exacte geregistreerde formule geeft 671 keer "geslaagd", ook in 276
  gevallen waar de meting meer dan zes meetfouten van de voorspelling ligt. Dat
  slagen is leeg: de voorspelling sluit niets uit;
- de code geeft 281 keer "gezakt", als bijwerking van de afkapping, niet
  volgens het geregistreerde criterium.

**6. Gelijkwaardige reparatie of inhoudelijke wijziging?**

| Geval | Oordeel |
|---|---|
| Woodbury-vorm bij een goed bepaalde fit (15.440 scores) | Wiskundig gelijkwaardige numerieke reparatie; bevestigd tot 2,9·10⁻⁷ |
| Woodbury-vorm met afkapping bij een zwakke richting (2.976 scores) | Inhoudelijk een andere statistiek dan geregistreerd; niet geregistreerd en niet zo bedoeld |
| Een grens "niet evalueerbaar" | Inhoudelijke wijziging; hoort in een registratie-addendum |
| De oorspronkelijke directe vorm | Volgt de formule beter (5 afwijkingen), maar geeft 5 keer een negatieve d², wat onmogelijk is |

De toelichting in de code en mijn eerdere bericht ("hetzelfde getal") kloppen
dus niet voor 16 % van de scores.

**7. Wat wordt beïnvloed?**

| | Aantal |
|---|---|
| Sessies waar "achtergehouden score geslaagd" anders is dan de exacte formule | 265 van 1.680 (code: gezakt; exact: geslaagd); 0 andersom |
| Einduitkomsten en identificaties | 0 (de score volgt na de bevriezing) |
| Controles (geslaagd/gezakt) | 0 (geen criterium gebruikt de score) |
| De geregistreerde hypothese | 0 (kosten volgen uit uitkomst en aantal metingen) |
| Gerapporteerde slaagpercentages | C3 bij k ≤ 0,0064, C7a en vergelijking (b). Voorbeeld C3 k = 0,0014: 8 van 40 geregistreerd, 35 van 40 volgens de exacte formule |

Alle 265 sessies hangen aan één instelling (200 kHz) en één kandidaat (F4,
meestal als niet-gekozen lid van de restgroep).

### Twee afzonderlijke problemen

| Probleem | Wat het raakt | Samenhang |
|---|---|---|
| Optimalisatie: de F4-fit bereikt zijn minimum niet betrouwbaar | Einduitkomsten, aantal metingen, platformverschillen | Issue #647 (multi-start), nog niet gestart |
| Onzekerheid: de score bij een praktisch niet-identificeerbare kandidaat | Alleen de gerapporteerde score | Nieuw; nog geen Issue |

Ze raken elkaar op één punt: een F4-fit die elders eindigt, levert een andere
slecht gestelde score.

## Opties (nog geen keuze gevraagd)

### Voor de verificatie in CI

| | Optie | Beoordeling |
|---|---|---|
| 1 | Herberekening alleen op het opnameplatform; CI controleert checksums en manifest | Eenvoudig, maar CI herberekent de F4-sessies dan niet meer |
| 2 | Referentiebestanden per platform | Niet stabiel zoals het nu is: twee Linux-groepen op dezelfde runner-soort. Zou per processorgroep een set vragen |
| 3 | Gepinde referentieomgeving (vaste BLAS-kern en SIMD-niveau) | Getest en **niet toereikend**: met de OpenBLAS-kern vastgezet op Haswell en AVX-512 in NumPy uitgeschakeld gaven zes runners drie verschillende uitkomsten (EPYC 9V74/9V45; Intel Xeon; EPYC 7763), één groep meer dan zonder vastzetten. Een container legt de processor niet vast. Wat wel zou moeten volstaan is niet onderzocht |
| 4 | CI herberekent hard alle sessies zonder F4 (overal identiek) en rapporteert de F4-sessies zonder ze af te dwingen | Verkleint de afgedwongen controle; alleen verdedigbaar als bewuste, vastgelegde beperking |
| 5 | De oorzaak wegnemen in het vervolg (#647), en tot dan de beperking vastleggen | Lost het probleem op waar het ontstaat; duurt het langst |

De oorspronkelijke Mac-resultaten blijven in elke optie byte-identiek.

### Voor de score

| | Optie | Beoordeling |
|---|---|---|
| a | Niets wijzigen; de beperking vastleggen in het rapport en het plan | Past bij "resultaten behouden, inclusief beperkingen"; de afwijking van de formule blijft bestaan |
| b | Registratie-addendum vóór deel 2a met een regel "niet evalueerbaar" | Inhoudelijke wijziging met eigen digest; deel 1 blijft zoals het is |
| c | De score van deel 1 naast de geregistreerde ook exact rapporteren, als aanvullende analyse | Verandert geen bestand; maakt het verschil zichtbaar |

## Wat ik niet heb vastgesteld

- Waarom de adaptieve meetkeuze in 38 sessies als eerste splitst.
- Of het weglaten van de bovengrens op 200 kHz de zwakke richtingen wegneemt.
- Of deel 2a (echte data) dezelfde scoreproblematiek krijgt; F4 komt daar ook
  als kandidaat voor.
- De invloed van de Python-patchversie (3.14.7 tegen 3.14.10); niet apart getest.

## Bestanden

Alle uitvoer staat apart in
`/private/tmp/claude-501/-Users-ataspinar-Documents-projects-physics-by-construction/b506b92c-60f4-40ba-8943-219db996a959/scratchpad/platform/`
(mappen `mac` en `linux`, plus de scripts). De scratchmap is tijdelijk; de
Linux-uitvoer staat ook 30 dagen als artefact bij de workflow-runs van de
analysetak.
