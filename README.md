# DIAGNOPLAN by Pruszyński 2027

Aplikacja pomagająca pacjentom przygotować się do 16 kategorii badań diagnostycznych wraz z odliczaniem, codziennymi przypomnieniami, kontrolą kolizji terminów, bazą wiedzy oraz bazą porównań radiologicznych.

## Najważniejsze funkcje
- **Inteligentna kontrola kolizji terminów (dla wszystkich 16 badań / 36 wariantów):**
  - wykrywa podwójny kontrast (jod+jod, jod+gadolin, gadolin+gadolin) tego samego dnia lub w odstępie < 48 godz., wyjaśnia ryzyko dla nerek i proponuje bezpieczną zmianę terminu,
  - wykrywa nakładające się badania oraz zbyt krótki odstęp (< 45 min po uwzględnieniu czasu pobytu w pracowni),
  - wykrywa kolizje kliniczne: dwa badania izotopowe (PET/scyntygrafia), kontrast jodowy przed scyntygrafią tarczycy, OGTT z PET-CT 18F-FDG, sedację / deprywację snu z innymi badaniami, sprzeczne przygotowanie (na czczo vs posiłek), biopsję przed obrazowaniem piersi oraz badania krwi po kontraście,
  - zawsze ostrzega przy kilku badaniach tego samego dnia i pyta o świadome potwierdzenie zapisu.
- **Prywatny zapis w pamięci urządzenia (`pamiec_urzadzenia.py`):** wizyty, checklista i motyw zapisują się wyłącznie w `localStorage` przeglądarki użytkownika.
- **Bezpieczne usuwanie badania:** okno z komunikatem *„Odwołaj wizytę w placówce — nie blokuj innym terminu!”*.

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
