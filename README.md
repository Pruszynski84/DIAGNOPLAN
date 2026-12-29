# DIAGNOPLAN by Pruszyński 2027

Aplikacja pomagająca pacjentom przygotować się do 16 kategorii badań diagnostycznych wraz z odliczaniem, codziennymi przypomnieniami, bazą wiedzy oraz bazą porównań radiologicznych.

## Najważniejsze funkcje
- **16 kategorii badań z ikonami SVG:** przygotowanie krok po kroku, wyraźne kafelki opcji (np. z kontrastem / bez kontrastu), informacja o wymogu skierowania oraz eksport przypomnień do kalendarza (`.ics`).
- **Prywatny zapis w pamięci urządzenia (`pamiec_urzadzenia.py`):** wizyty, checklista i motyw zapisują się wyłącznie w `localStorage` przeglądarki użytkownika.
- **Bezpieczne usuwanie badania:** wyskakujące okno z wyraźnym komunikatem *„Odwołaj wizytę w placówce — nie blokuj innym terminu!”*.
- **Baza wiedzy o badaniach i Baza porównań radiologicznych:** opisy badań, przeciwwskazania, przeszukiwalny słowniczek i porównania radiologiczne.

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
