# DIAGNOPLAN by Pruszyński 2027

Aplikacja pomagająca pacjentom przygotować się do 16 kategorii badań diagnostycznych wraz z odliczaniem, codziennymi przypomnieniami oraz bazą wiedzy.

## Najważniejsze funkcje
- **🩺 Badania (Przygotowanie i terminy):** 16 badań z wektorowymi ikonami SVG, wyraźnymi kafelkami wyboru opcji (np. z kontrastem / bez kontrastu), informacją o wymogu skierowania oraz eksportem przypomnień do kalendarza (`.ics`).
- **📚 Baza wiedzy o badaniach:** pod ikonami każdego z 16 badań opis: na czym polega badanie, po co się je wykonuje, przeciwwskazania, wymóg skierowania (NFZ i prywatnie), najczęstsze słówka lekarzy/radiologów w wyniku oraz ogólny przeszukiwalny słowniczek pojęć.
- **Zasada interpretacji:** wyraźne podkreślenie, że za każdą interpretację wyniku odpowiada lekarz kierujący lub prowadzący.
- **Motywy i responsywność:** domyślnie zgodny z motywem telefonu (📱 Telefon / ☀️ Jasny / 🌙 Ciemny), dopasowany do smartfonów i PC.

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
