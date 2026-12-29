# DIAGNOPLAN by Łukasz Pruszynski

Aplikacja pomagająca pacjentom przygotować się do badań diagnostycznych (TK, MR, PET-CT, Scyntygrafia, RTG, USG, Mammografia, Mammografia CESM, Biopsja, Kolonoskopia, Gastroskopia) wraz z odliczaniem i codziennymi przypomnieniami.

## Funkcje
- Wybór motywu: **zgodny z motywem telefonu (domyślny)**, **Jasny** lub **Ciemny**.
- Podział badań na warianty (w tym połączona zakładka **Biopsja** z podziałem w środku na biopsję pod kontrolą mammografii oraz z kontrastem).
- Harmonogram codziennych przypomnień, checklista i eksport do kalendarza (`.ics`).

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
