# DIAGNOPLAN by Pruszyński 2027

Aplikacja pomagająca pacjentom przygotować się do 16 kategorii badań diagnostycznych wraz z odliczaniem, codziennymi przypomnieniami, kontrolą kolizji terminów, wyszukiwarką placówek z lokalizacją, bazą wiedzy oraz bazą porównań radiologicznych.

## Najważniejsze funkcje
- **📍 Gdzie wykonać badanie (`baza_placowek.py`):** wyszukiwarka z przyciskiem **SZUKAJ**, automatycznym sugerowaniem lokalizacji (orientacyjnie z sieci + dokładny przycisk **🎯 Wykryj moją lokalizację** przez GPS z zapasowym fallbackiem IP), wyliczaniem najbliższej placówki z odległością w km dla miejscowości spoza bazy oraz zapamiętywaniem miasta pacjenta w `localStorage`.
- **Inteligentna kontrola kolizji terminów:** wykrywanie kolizji kontrastu (< 48 h), nakładających się godzin, badań izotopowych, sedacji oraz sprzecznych przygotowań dla wszystkich 16 badań.
- **Prywatny zapis w pamięci urządzenia (`pamiec_urzadzenia.py`):** wizyty (sortowane chronologicznie datami), checklista, motyw i miejscowość zapisują się wyłącznie w `localStorage` przeglądarki użytkownika.
- **Baza wiedzy o badaniach & Baza porównań radiologicznych:** opisy 16 badań, wymóg skierowania, 34 porównania radiologiczne oraz informacje o aplikacji, autorze i prawach autorskich.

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
