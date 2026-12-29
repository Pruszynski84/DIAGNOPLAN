# DIAGNOPLAN by Pruszyński 2027

Aplikacja pomagająca pacjentom przygotować się do 16 kategorii badań diagnostycznych wraz z odliczaniem, codziennymi przypomnieniami, bazą wiedzy oraz bazą porównań radiologicznych.

## Najważniejsze funkcje
- **Prywatny zapis w pamięci urządzenia (`pamiec_urzadzenia.py`):** wizyty, checklista i motyw zapisują się wyłącznie w `localStorage` przeglądarki na telefonie lub komputerze użytkownika (z automatycznym rozpoznawaniem typu urządzenia: iPhone, iPad, Android, Mac, Windows, Linux). Inni użytkownicy nie widzą Twoich badań, a serwer nie przechowuje danych pacjentów.
- **Bezpieczne usuwanie wizyty:** podczas usuwania terminu wyświetla się wyraźne przypomnienie o konieczności odwołania wizyty bezpośrednio w rejestracji placówki, aby zwolnione miejsce mogło posłużyć innemu pacjentowi.
- **Nawigacja:**
  - Rząd 1: `🩺 Badania` | `📅 Terminy` | `🔔 Plan`
  - Rząd 2: `📚 Baza wiedzy o badaniach`
  - Rząd 3: `🦉 Baza porównań radiologicznych`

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
