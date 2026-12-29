# DIAGNOPLAN by Pruszyński 2027

Aplikacja pomagająca pacjentom przygotować się do badań diagnostycznych (TK, MR, PET-CT, Scyntygrafia, RTG, USG, Mammografia, Mammografia CESM, Biopsja, Kolonoskopia, Gastroskopia) wraz z odliczaniem i codziennymi przypomnieniami.

## Funkcje
- Responsywna siatka kafelków z dużymi, wektorowymi logotypami SVG dla każdego badania (`ikony.py`): **2 kafelki w rzędzie na telefonie**, 3 na tablecie, 4 na PC.
- Kompaktowa, 1-wierszowa nawigacja (*Badania / Terminy / Plan*) także na telefonie.
- Wyśrodkowane logo z automatycznym dopasowaniem do motywu jasnego i ciemnego (`logo_light.png`, `logo_dark.png`).
- Wybór motywu: **zgodny z motywem telefonu (domyślny)**, **Jasny** lub **Ciemny**.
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
