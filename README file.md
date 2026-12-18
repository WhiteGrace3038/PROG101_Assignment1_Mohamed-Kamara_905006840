# ClinicStock SL

**A community health clinic medicine stock monitoring and alert system (logical design)**

PROG101: Principles of Programming Logic and Design, Individual Assignment 1
Limkokwing University of Creative Technology, Sierra Leone
Student: [YOUR FULL NAME] | ID: [YOUR STUDENT ID] | Examiner: Elijah Fullah

## The problem

Many community clinics in Sierra Leone track medicine on paper. Staff count stock by hand and miss expiry dates. This causes **stock-outs** (medicine runs out before it is reordered) and **wastage** (medicine expires unnoticed).

## The solution

ClinicStock SL is a simple, offline-friendly menu system that:

1. Records medicine **received**
2. Records medicine **dispensed** (blocks expired medicine, refuses to dispense more than is in stock)
3. **Checks** the status of one medicine
4. Generates an **alert report** of everything needing attention

Every medicine is classified as `OK`, `LOW`, `CRITICAL`, `EXPIRING SOON` or `EXPIRED`.

| Rule | Value |
| --- | --- |
| LOW | quantity <= 20 |
| CRITICAL | quantity <= 10 |
| EXPIRING SOON | 90 days or fewer to expiry |
| EXPIRED | 0 days or fewer to expiry |

## Repository contents

| File / folder | Description |
| --- | --- |
| `PROG101_Assignment1_Report.docx` | Full report: rationale, algorithm, pseudocode, flowcharts, modules, expected outputs |
| `flowcharts/` | Flowgorithm files (`.fprg`) and exported images of the three flowcharts |
| `clinicstock.py` | Reference implementation that follows the pseudocode |
| `test_clinicstock.py` | Runs the 10 expected-output scenarios from the report |

## Modules

Main, LoadInitialStock, DisplayMenu, ReceiveStock, DispenseMedicine, CheckStockStatus, GenerateAlertReport, plus the functions IsValidQuantity, FindMedicine and ClassifyStock.

## How to run

Flowcharts: install [Flowgorithm](http://www.flowgorithm.org), open a `.fprg` file from `flowcharts/` and press F5 to run.

Reference code (Python 3):

```
python clinicstock.py        # interactive menu
python test_clinicstock.py   # the 10 test scenarios
```

## SDG alignment

SDG 3 (Good Health and Well-being), SDG 9 (Industry, Innovation and Infrastructure), SDG 12 (Responsible Consumption and Production).

## Open source and Digital Public Good

The project is open source (MIT licence), uses open formats, stores no patient data, and runs on low-cost devices offline. Contributions are welcome: Krio and Mende translations, new medicine lists, SMS alerts, bug fixes and training guides. Open an issue or a pull request.

## Licence

MIT
