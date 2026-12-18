# Testresultat – Inside Temperature API

## Om testningen

Jag har testat mitt API manuellt för att kontrollera att det fungerar enligt kraven i uppgiften.

Jag har använt Postman och ClimateRelay för att genomföra testerna.

## Testinformation

- Testdatum: 2026-12-17
- Testmetod: Manuell testning
- Testverktyg: Postman och ClimateRelay
- Testområde: Inside Temperature
- Testmiljö: Python och FastAPI

## Syfte

Syftet med testningen är att kontrollera att API:et:

- Tar emot korrekta temperaturmätningar.
- Sparar den senaste giltiga mätningen.
- Kan hämta den senaste mätningen.
- Nekar felaktig information.
- Visar rätt statuskoder och felmeddelanden.
- Fungerar tillsammans med ClimateRelay.

## Testresultat

| Test-ID | Vad testas? | Förväntat resultat | Faktiskt resultat | Status |
| --- | --- | --- | --- | --- |
| TC-01 | GET utan sparad mätning | 404 | 404 | PASS |
| TC-02 | POST med giltig temperatur på 22.5 °C | 201 | 201 | PASS |
| TC-03 | GET av sparad mätning | 200 och värdet 22.5 | 200 och värdet 22.5 | PASS |
| TC-04 | POST med negativ temperatur på -5 °C | 422 | 422 | PASS |
| TC-05 | GET efter felaktig POST | 200 och tidigare värde 22.5 | 200 och värdet 22.5 | PASS |
| TC-06 | POST med tomt deviceId | 422 | 422 | PASS |
| TC-07 | POST med endast mellanslag i deviceId | 422 | 422 | PASS |
| TC-08 | POST med type humidity | 422 | 422 | PASS |
| TC-09 | POST med location outside | 422 | 422 | PASS |
| TC-10 | POST med enheten °F istället för °C | 422 | 422 | PASS |
| TC-11 | POST med texten abc istället för temperatur | 422 | 422 | PASS |
| TC-12 | POST med Infinity som temperatur | 422 | 422 | PASS |
| TC-13 | POST med abc som timestamp | 422 | 422 | PASS |
| TC-14 | POST med timestamp utan tidszon | 422 | 422 | PASS |
| TC-15 | POST utan deviceId | 422 | 422 | PASS |
| TC-16 | POST utan type | 422 | 422 | PASS |
| TC-17 | POST utan location | 422 | 422 | PASS |
| TC-18 | POST utan value | 422 | 422 | PASS |
| TC-19 | POST utan unit | 422 | 422 | PASS |
| TC-20 | POST utan timestamp | 422 | 422 | PASS |
| TC-21 | POST med ny temperatur på 25.5 °C och GET | 201 och 200 med värdet 25.5 | 201 och 200 med värdet 25.5 | PASS |
| TC-22 | POST och GET med temperatur på 0 °C | 201 och 200 med värdet 0 | 201 och 200 med värdet 0 | PASS |
| TC-23 | Test med ClimateRelay | POST 201 och GET 200 | POST 201 och GET 200 | PASS |

## Förklaring av statuskoder

| Statuskod | Betydelse |
| --- | --- |
| 200 | Mätningen har hämtats. |
| 201 | Mätningen har sparats. |
| 404 | Det finns ingen sparad mätning. |
| 422 | Informationen är felaktig eller saknas. |

## Förklaring av teststatus

- PASS: Resultatet stämmer med det förväntade resultatet.
- FAIL: Resultatet stämmer inte med det förväntade resultatet.

## Sammanfattning

| Resultat | Antal |
| --- | --- |
| Genomförda testfall | 23 |
| Godkända testfall | 23 |
| Underkända testfall | 0 |
| Andel godkända testfall | 100 % |

## Slutsats

Alla 23 testfall blev godkända.

API:et kunde ta emot, kontrollera, spara och hämta temperaturmätningar.

När jag skickade in felaktig information fick jag ett felmeddelande och den senaste giltiga mätningen fanns kvar.

Jag kontrollerade även att en ny giltig mätning ersatte den tidigare mätningen och att API:et fungerade tillsammans med ClimateRelay.

Resultaten från mina tester stämde med de förväntade resultaten.