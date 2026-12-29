# DIAGNOPLAN by Pruszyński 2027

Aplikacja pomagająca pacjentom przygotować się do 16 kategorii badań diagnostycznych wraz z odliczaniem, codziennymi przypomnieniami, bazą wiedzy oraz bazą porównań radiologicznych.

## Najważniejsze funkcje
- **Ikona „Skrót na pulpit” w prawym górnym rogu (zawsze widoczna):** dla komputerów (Windows / macOS / Linux) pobiera gotowy plik **`DIAGNOPLAN.html`** uruchamiany bezpośrednio przez domyślną przeglądarkę bez blokad systemowych; dla iPhone'a i Androida wyświetla 3-krokową instrukcję przypięcia na ekran główny.
- **Prywatny zapis w pamięci urządzenia (`pamiec_urzadzenia.py`):** wizyty, checklista i motyw zapisują się wyłącznie w `localStorage` przeglądarki użytkownika.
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
