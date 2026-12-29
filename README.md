# DIAGNOPLAN by Pruszyński 2027

Aplikacja pomagająca pacjentom przygotować się do badań diagnostycznych wraz z odliczaniem i codziennymi przypomnieniami.

## Zakres badań (16 kafelków)
- **Obrazowe i medycyna nuklearna:** TK, MR, PET-CT, Scyntygrafia, RTG, USG, Mammografia, Mammografia CESM.
- **Zabiegowe / endoskopowe:** Biopsja (tarczycy BAC pod kontrolą USG, piersi pod kontrolą MMG oraz MMG z kontrastem), Kolonoskopia, Gastroskopia.
- **Laboratoryjne i genetyczne:** Badania z krwi (6 rozwijanych kategorii szczegółowego przygotowania), Markery nowotworowe (3 kategorie), Badania genetyczne (krew żylna / wymaz).
- **Neurofizjologiczne:** EEG (w czuwaniu i po deprywacji snu), EMG (ENG / EMG igłowe).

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
