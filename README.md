# DIAGNOPLAN by Pruszyński 2027

Aplikacja pomagająca pacjentom przygotować się do badań diagnostycznych wraz z odliczaniem i codziennymi przypomnieniami.

## Najważniejsze funkcje
- **16 kategorii badań** z wektorowymi logotypami SVG w responsywnej siatce (2 w rzędzie na telefonie, 3 na tablecie, 4 na PC).
- **Duże, ikonowe kafelki opcji z opisem** wewnątrz każdej sekcji badania (zamiast małych kropek wyboru) – m.in. *Z kontrastem / Bez kontrastu*, rodzaje biopsji, znieczulenie / bez znieczulenia, 6 profili badań z krwi, markery, warianty genetyczne, EEG w czuwaniu i po deprywacji snu.
- **Przełącznik motywu** (📱 Telefon / ☀️ Jasny / 🌙 Ciemny) z automatycznym dopasowaniem logo i kolorów.
- **Harmonogram codziennych przypomnień**, interaktywna checklista i eksport do kalendarza (`.ics`).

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
