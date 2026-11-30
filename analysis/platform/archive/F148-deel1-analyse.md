# F148 deel 1 — analyse na jouw beslissingen (2026-11-30)

Alles hieronder is alleen-lezen gedaan: de vastgelegde resultaten, de
registratie, de kalibratiebestanden en de code zijn niet aangeraakt. De
review van deel 1 loopt nog.

## 1. "Niet te onderscheiden" met één kandidaat

**Oordeel: een tekortkoming in de registratie.** De code volgt de tekst
letterlijk; het is geen implementatiefout.

De oorzaak is een gat tussen twee regels:

- **5.3 (beslist)** eist dat elke andere kandidaat verworpen is *tegen de
  winnaar zelf*.
- **5.4** bouwt de restgroep R uit de kandidaten die door *niemand* verworpen
  zijn.

Bij drie kandidaten kan een kandidaat dus verworpen zijn door een derde, niet
door de winnaar. Dan blijft de winnaar alleen over in R, maar 5.3 beslist
niet. 5.4 zegt dan "elke andere in R is structureel"; zonder anderen is dat
leeg waar, en de uitkomst wordt "niet te onderscheiden" met een groep van één.

Concreet voor F1, F2, F4 (R1 en R2): F2 wordt verworpen tegen F4 (genest,
5.1), F4 wordt verworpen tegen F1 (5.2), en F1 is nooit met F2 vergeleken
omdat F2 al weg was. Het gat bestaat ook zonder genest paar, bij drie
niet-geneste kandidaten met ongelijke gekalibreerde drempels.

**Impact op de bestaande resultaten: geen.** In alle 1.680 vastgelegde
sessies (960 controles, 720 vergelijking) komt het geval 0 keer voor. Alleen
U1 heeft in deel 1 meer dan twee kandidaten, en daar is de groep steeds
F5a + F5b.

**Verwachting voor deel 2a:** op resonantiedata past F1 (een RC-filter) zo
slecht dat hij buiten de mededinging valt. Het geval is daar dus
onwaarschijnlijk, maar niet uitgesloten, vooral niet in de conditionele
tweede analyse.

### Opties

| | Optie | Gevolg |
|---|---|---|
| A | Niets wijzigen; het rapport benoemt het geval | De inconsistente uitkomst kan in 2a verschijnen |
| B | Een afzonderlijk vastgelegde verduidelijking vóór 2a: blijft de winnaar alleen over zonder dat 5.3 beslist, dan gaat de sessie door en eindigt ze zo nodig als "niet beslist binnen het budget" | Voorzichtig; maakt nooit een beslissing die er anders niet was; deel 1 verandert aantoonbaar niet |
| C | Het geval als "beslist" lezen | Verlaagt de lat achteraf; verwerping is met gekalibreerde drempels niet overdraagbaar |

**Mijn advies: B**, als addendum met eigen digest naast de bevroren
registratie (die zelf ongewijzigd blijft), gemerged vóórdat 2a iets berekent,
met een test dat alle 1.680 sessies van deel 1 identiek blijven.

## 2. Is de F4-fit de oorzaak van beide negatieve resultaten?

Ik heb de 120 betrokken sessies opnieuw afgespeeld met de ongewijzigde code
(C3 bij k = 0,0064; vergelijking (b) bij 1,5 T onder S1 en S3). Alle 120
geven exact de vastgelegde uitkomst.

| Reeks | "Buiten de familie" | χ² van F4 daarin (44 vrijheidsgraden) | F4 slechter dan F2 |
|---|---|---|---|
| C3, k = 0,0064 | 6 van 40 | 130–205 | 6 van 6 |
| Vergelijking, S1 | 6 van 40 | 82–97 | 6 van 6 |
| Vergelijking, S3 | 16 van 40 | 92–170 | 16 van 16 |

**Wat vaststaat.** In alle 28 sessies die "buiten de familie" eindigen is F4
verworpen op zijn χ², niet op convergentie of de residucontrole. F4 is hier
het ware systeem, dus een fit die zijn minimum bereikt zou rond 44 uitkomen.
Bovendien past F4 er slechter dan F2, terwijl F4 het systeem F2 vrijwel
omvat. De geregistreerde fit bereikt daar dus zijn minimum niet.

**Wat niet vaststaat.**

- *Dat het startrooster het mechanisme is.* Dat is de verklaring van de
  sessie; mijn herhaling toont alleen dát het minimum gemist wordt. Een
  kanttekening: F4's bereik begint bij k = 0,0003, dus F2 zit er net niet
  exact in.
- *Dat C3 anders geslaagd zou zijn.* Zonder de 6 gemiste fits blijven er
  2 sessies waarin F4 goed past maar F2 niet verworpen wordt. Dat zou 38 van
  40 kunnen geven, precies de grens. Niet aantoonbaar zonder nieuwe berekening.
- *Dat de hypothese anders gesteund zou zijn.* De adaptieve strategie mist
  het minimum vaker (16 tegen 6). Dat kan aan het rooster liggen, maar ook
  aan de adaptieve meetkeuze zelf.

**Conclusie:** de gemiste fit is de directe oorzaak van elke uitkomst "buiten
de familie". Of hij de enige oorzaak van beide negatieve resultaten is, is
niet bevestigd. De tekst in het plan en de PR zegt nu nog "mostly from" en
"main cause"; dat laat ik na de review afzwakken tot "te bevestigen".

Bijvangst: ook in de wél besliste sessies is F4 bij minstens één tussentijdse
blik slechter dan F2 (62 van 69). Het probleem is dus breder dan de
mislukte sessies.

## 3. De gerepareerde achtergehouden score

De reviewer krijgt dit punt expliciet mee (staat op het Issue). Mijn eigen
controle, los daarvan:

- **Wiskundig:** de nieuwe vorm is de Woodbury-identiteit van de
  geregistreerde formule en is exact gelijk zolang de informatiematrix
  inverteerbaar is.
- **Numeriek:** tegen een exacte referentie (breukrekening) klopt de nieuwe
  code op 10 cijfers bij elke conditionering die ik probeerde. De oude vorm
  wijkt af naarmate de matrix slechter geconditioneerd is (0,3 % en 3 % in
  mijn twee slechtste gevallen).
- **Eén kanttekening:** bij een *exact* singuliere matrix valt de covariantie
  van de fit terug op een pseudo-inverse. De nieuwe score rekent dan met
  oneindige onzekerheid in de onbepaalde richting en geeft een kleinere d²
  (in mijn voorbeeld 0,0016 tegen 0,0062). Dat is verdedigbaar, maar het is
  dan niet "hetzelfde getal". Of dit in de resultaten voorkomt weet ik niet;
  de reviewer moet het beoordelen.

## 4. Voorstel: afzonderlijk geregistreerd vervolg met multi-start

Niet gebouwd, niet uitgevoerd.

**Methode.** Least squares vanaf de vijf beste roosterpunten in plaats van
alleen het beste; het kleinste χ² wint, bij gelijkstand het eerste. Zelfde
rooster, zelfde bereiken, zelfde toleranties. Voor alle leden gelijk, zodat
er één regel blijft.

**Opzet.**

| Onderdeel | Voorstel |
|---|---|
| Vastlegging | Eigen registratie met eigen digest, via een eigen PR vóór de eerste berekening |
| Oorspronkelijke resultaten | Blijven het primaire resultaat van deel 1; eigen bestanden voor het vervolg |
| Code | De nieuwe fit als benoemde variant; de standaard blijft de geregistreerde |
| Kalibratie | Opnieuw onder de nieuwe fit, zelfde seeds, in een eigen bestand |
| Oude seeds (1–40) | Beide methoden, gelabeld als verkennend: de methode is bedacht ná het zien van deze seeds |
| Nieuwe seeds | Beide methoden op 40 nieuwe seeds; dit is de bevestigende toets |
| Primaire maat | Aantal "buiten de familie" bij waar systeem F4, gepaard per seed |
| Secundair | C3 bij k = 0,0064 en de hypothese van de vergelijking op de nieuwe seeds |
| Bewaking | Alle andere controles opnieuw; een controle die onder de nieuwe fit faalt, blijft staan |

Beide methoden op beide sets seeds draaien scheidt het effect van de methode
van het effect van de seeds.

**Rekentijd.** De fit wordt ongeveer vijf keer duurder. Ruwe schatting: 3 tot
5 uur in totaal; niet gemeten.

**Keuzes voor jou, als je het wilt:**

1. Vijf beste roosterpunten, of alle roosterpunten (zekerder, veel trager)?
2. Voor alle leden, of alleen F4?
3. Toont de pagina van deel 3 alleen het oorspronkelijke resultaat, of beide naast elkaar?
4. Vóór deel 2a, of pas na deel 4?

**Mijn advies:** vijf punten, alle leden, beide tonen, en ná deel 2a/2b als
eigen Issue. Deel 2a hangt er niet van af.
