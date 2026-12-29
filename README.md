# DIAGNOPLAN by Łukasz Pruszynski

Aplikacja pomagająca pacjentom przygotować się do badań diagnostycznych (TK, MR, PET-CT, Scyntygrafia, Kolonoskopia, Gastroskopia, Mammografia, Mammografia CESM, Biopsja pod kontrolą mammografii oraz Biopsja pod kontrolą mammografii z kontrastem) wraz z odliczaniem i codziennymi przypomnieniami.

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

## Struktura projektu

- `.streamlit/config.toml` – ciemny motyw silnika Streamlit.
- `baza_badan.py` – edycja zaleceń i dodawanie nowych badań/wariantów.
- `style.py` – modyfikacja wyglądu OLED i responsywnego układu.
- `logika.py` – zapis danych do JSON, komunikaty i eksport kalendarza `.ics`.
- `app.py` – układ ekranów i nawigacja.
