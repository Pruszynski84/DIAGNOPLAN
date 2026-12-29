# DIAGNOPLAN by Pruszyński 2027

Aplikacja pomagająca pacjentom przygotować się do 16 kategorii badań diagnostycznych wraz z odliczaniem, codziennymi przypomnieniami, bazą wiedzy oraz bazą porównań radiologicznych.

## Nawigacja i funkcje
- **Rząd 1:** `🩺 Badania` | `📅 Terminy` | `🔔 Plan`
- **Rząd 2:** `📚 Baza wiedzy o badaniach` — opis 16 badań, wymóg skierowania (NFZ/prywatnie), przeciwwskazania, słowniczek.
- **Rząd 3:** `🦉 Baza porównań radiologicznych` — 34 sprawdzone skojarzenia z opisów radiologicznych podzielone na 4 kategorie z ikonami (*Rzeczy i przedmioty*, *Zwierzęta i ptaki*, *Natura i rośliny*, *Kuchnia i jedzenie*) wraz z wyszukiwarką (m.in. mleczna szyba, dziób ptaka, oko sowy, pączkujące drzewo, plaster miodu, popcorn).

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
