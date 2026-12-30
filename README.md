# DIAGNOPLAN by Pruszyński 2027

Aplikacja pomagająca pacjentom przygotować się do 16 kategorii badań diagnostycznych wraz z odliczaniem, codziennymi przypomnieniami, kontrolą kolizji terminów, wyszukiwarką placówek, bazą wiedzy oraz bazą porównań radiologicznych.

## Najważniejsze funkcje
- **📍 Gdzie wykonać badanie (`baza_placowek.py`):** wyszukiwarka placówek po miejscowości (bez wrażliwości na polskie znaki) obejmująca **Radomskie Centrum Onkologii**, 12 pracowni **POLMED Diagnostyka** oraz **Centra Medyczne POLMED**, z bezpośrednimi linkami do stron placówek, numerami rejestracji i możliwością szybkiego wpisania placówki do formularza terminu.
- **Inteligentna kontrola kolizji terminów:** wykrywanie kolizji kontrastu (< 48 h), nakładających się godzin, badań izotopowych, sedacji oraz sprzecznych przygotowań dla wszystkich 16 badań.
- **Prywatny zapis w pamięci urządzenia (`pamiec_urzadzenia.py`):** wizyty układane chronologicznie datami w `localStorage` przeglądarki użytkownika.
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
