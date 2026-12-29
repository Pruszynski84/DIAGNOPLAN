# DIAGNOPLAN by Pruszyński 2027

Aplikacja pomagająca pacjentom przygotować się do 16 kategorii badań diagnostycznych wraz z odliczaniem, codziennymi przypomnieniami, bazą wiedzy oraz bazą porównań radiologicznych.

## Najważniejsze funkcje
- **Ikona „Skrót na pulpit” z automatycznym ukrywaniem:** widoczna w prawym górnym rogu do momentu zapisania skrótu na pulpicie / ekranie głównym. Po uruchomieniu aplikacji ze skrótu na iPhonie, Androidzie lub komputerze (`?skrot=1`, tryb `standalone` lub zdarzenie `appinstalled`) przycisk znika automatycznie i ten stan zapisuje się w pamięci tego urządzenia.
- **Prywatny zapis w pamięci urządzenia (`pamiec_urzadzenia.py`):** wizyty, checklista, motyw i status skrótu zapisują się wyłącznie w `localStorage` przeglądarki użytkownika.
- **Bezpieczne usuwanie badania:** wyskakujące okno z wyraźnym komunikatem *„Odwołaj wizytę w placówce — nie blokuj innym terminu!”*.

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
