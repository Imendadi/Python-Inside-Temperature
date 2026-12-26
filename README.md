# Inside Temperature API

## Om projektet

I den här uppgiften har jag skapat ett API med Python och FastAPI som tar emot temperaturmätningar inomhus från ClimateRelay.

API:et kontrollerar att informationen som skickas in är korrekt och sparar den senaste giltiga mätningen. Om något är fel sparas inte mätningen.

## Installation

### Steg 1 – Skapa en virtuell miljö

Öppna projektmappen och skriv följande i terminalen:

```powershell
python -m venv .venv
```

### Steg 2 – Aktivera den virtuella miljön

```powershell
.\.venv\Scripts\Activate.ps1
```

### Steg 3 – Installera FastAPI och Uvicorn

FastAPI används för att skapa API:et och Uvicorn används för att starta och köra API-servern.

Installera FastAPI och Uvicorn manuellt:

```powershell
python -m pip install fastapi uvicorn
```

Alternativt kan alla paket som behövs för projektet, inklusive FastAPI, Uvicorn och Pydantic, installeras direkt från `requirements.txt`:

```powershell
python -m pip install -r requirements.txt
```

## Starta API:et

Skriv följande i terminalen:

```powershell
python -m uvicorn main:app --reload
```

## Endpoints

### POST

Tar emot och sparar en temperaturmätning.

`http://127.0.0.1:8000/api/measurements/inside/temperature`

### GET

Hämtar den senaste giltiga temperaturmätningen.

`http://127.0.0.1:8000/api/measurements/inside/temperature/latest`

## Projektets filer

- **main.py** – Här finns mina POST- och GET-anrop.
- **models.py** – Här kontrolleras att informationen är korrekt.
- **service.py** – Här sparas och hämtas den senaste mätningen.
- **requirements.txt** – Här finns de paket som behövs för att köra programmet.
- **.gitignore** – Här anges vilka filer och mappar som Git ska ignorera.
- **README.md** – Här beskriver jag mitt projekt.
- **TESTRESULTAT.md** – Här finns dokumentationen av mina genomförda testfall och testresultat.

## Kontroller av informationen

För att en mätning ska kunna sparas måste följande stämma:

- Alla obligatoriska fält måste finnas med.
- deviceId får inte vara tomt eller bara innehålla mellanslag.
- type ska vara temperature.
- location ska vara inside.
- Temperaturen måste vara ett giltigt tal och får inte vara oändlig.
- Temperaturen får inte vara negativ.
- Enheten ska vara °C.
- Datum och tid måste vara giltiga och innehålla en tidszon.

Om informationen är felaktig behålls den senaste giltiga mätningen.

## Statuskoder

| Statuskod | Betydelse |
| --- | --- |
| 200 | Mätningen har hämtats. |
| 201 | Mätningen har sparats. |
| 404 | Det finns ingen sparad mätning. |
| 422 | Informationen är felaktig eller saknas. |

## ClimateRelay

Jag har även testat att mitt API fungerar tillsammans med ClimateRelay.

För att starta ClimateRelay använder jag följande kommando i mappen där ClimateRelay.exe finns:

```powershell
.\ClimateRelay.exe -type inside-temp -url http://127.0.0.1:8000/api/measurements/inside/temperature
```

## Testning

Jag har testat mitt API manuellt i Postman. Jag har skickat in både korrekt och felaktig information för att kontrollera att API:et fungerar som det ska.

Jag har även kontrollerat att felaktiga mätningar inte ersätter den senaste giltiga mätningen.

### Mina testresultat

| Resultat | Antal |
| --- | --- |
| Antal testfall | 23 |
| Godkända testfall | 23 |
| Underkända testfall | 0 |

Mer information om mina genomförda testfall och resultat finns i [TESTRESULTAT.md](TESTRESULTAT.md).

## Lagring

Jag använder ingen databas i mitt projekt. Den senaste giltiga mätningen sparas i programmets minne. När programmet stängs av försvinner den sparade mätningen.

## AI-användning

Jag har använt ChatGPT som stöd under uppgiften. Jag har fått hjälp med koden och förklaringar.

Jag har själv kört programmet och genomfört testerna i Postman samt kontrollerat att API:et fungerar tillsammans med ClimateRelay.
