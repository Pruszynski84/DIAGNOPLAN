# DIAGNOPLAN by Pruszyński 2027

Aplikacja pomagająca pacjentom przygotować się do badań diagnostycznych (TK, MR, PET-CT, Scyntygrafia, RTG, USG, Mammografia, Mammografia CESM, Biopsja, Kolonoskopia, Gastroskopia) wraz z odliczaniem i codziennymi przypomnieniami.

## Funkcje
- Wyśrodkowane logo z automatycznym dopasowaniem do motywu jasnego i ciemnego (`logo_light.png`, `logo_dark.png`).
- Responsywny układ zoptymalizowany jednocześnie na **PC** (szeroki układ, 3 kolumny kafelków, siatka przygotowań 2×2) i **smartfony**.
- Wybór motywu: **zgodny z motywem telefonu / systemu (domyślny)**, **Jasny** lub **Ciemny**.
- Harmonogram codziennych przypomnień, interaktywna checklista i eksport do kalendarza (`.ics`).

## Uruchomienie lokalne

```bash
cd diagnoplan
python -m venv .venv

# macOS / Linux:
source .venv/bin/activate
# Windows (PowerShell):
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
streamlit run app.py
```
