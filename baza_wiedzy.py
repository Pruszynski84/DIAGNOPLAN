# Baza wiedzy o badaniach diagnostycznych, zasadach skierowań oraz słowniczek pojęć w wynikach.

INTERPRETATION_NOTICE = (
    "Za każdą interpretację wyniku badania odpowiada wyłącznie lekarz kierujący lub prowadzący. "
    "Opis radiologa albo wynik z laboratorium to tylko element układanki – sam pojedynczy zapis "
    "bez zestawienia z Twoimi objawami, historią choroby i innymi badaniami nie stanowi diagnozy."
)

COMMON_RADIOLOGY_GLOSSARY = [
    (
        "Zmiana ogniskowa",
        "Obszar w narządzie wyglądający inaczej niż otaczająca go zdrowa tkanka. Samo słowo NIE oznacza nowotworu – może to być torbiel, naczyniak, blizna, zmiana zapalna albo guzek wymagający dalszej oceny.",
    ),
    (
        "Torbiel prosta",
        "Łagodny, gładkościenny pęcherzyk wypełniony płynem. Bardzo częste, niegroźne znalezisko w nerkach, wątrobie, tarczycy czy piersiach.",
    ),
    (
        "Naczyniak",
        "Najczęstsza łagodna zmiana naczyniowa (skupisko drobnych naczyń krwionośnych), często wykrywana przypadkowo w wątrobie lub trzonach kręgów.",
    ),
    (
        "Zwapnienia",
        "Drobne złogi soli wapnia w tkankach. Często są śladem przebytego dawniej stanu zapalnego lub naturalnego starzenia; w piersiach (mikrozwapnienia) wymagają oceny ich kształtu i układu w skali BI-RADS.",
    ),
    (
        "Węzły chłonne odczynowe / niepowiększone",
        "Węzły reagujące na zwykłą infekcję, stan zapalny lub prawidłowej wielkości. Zwykle mają zachowaną zatokę tłuszczową i łagodny charakter.",
    ),
    (
        "Hipodensyjna / Hiperdensyjna (w TK)",
        "Określenie gęstości tkanki na tomografii komputerowej: hipodensyjna jest ciemniejsza od otoczenia (np. płyn, tłuszcz, torbiel), a hiperdensyjna jaśniejsza (np. zwapnienie, świeża krew, kontrast).",
    ),
    (
        "Hipoechogeniczna / Hiperechogeniczna / Bezechowa (w USG)",
        "Określenie sposobu odbijania fal ultradźwiękowych: bezechowa (czarna) to zwykle płyn/torbiel, hipoechogeniczna jest ciemniejsza od otoczenia, a hiperechogeniczna jaśniejsza (np. tłuszcz, naczyniak, kamień).",
    ),
    (
        "Hiperintensywna / Hipointensywna (w MR)",
        "Określenie jasności sygnału w rezonansie magnetycznym w danej sekwencji (np. T1, T2, FLAIR). Hiperintensywna świeci jaśniej, hipointensywna jest ciemniejsza.",
    ),
    (
        "Restrykcja dyfuzji (DWI / ADC)",
        "Ograniczenie swobodnego ruchu cząsteczek wody w tkance w badaniu MR. Występuje m.in. w świeżym niedokrwieniu, gęstym płynie zapalnym (ropniu) lub w tkankach bogatokomórkowych – zawsze wymaga korelacji z całym obrazem.",
    ),
    (
        "Wzmocnienie kontrastowe",
        "Zjawisko jaśniejszego uwidocznienia tkanki lub zmiany po podaniu środka kontrastowego – pokazuje jej ukrwienie i pomaga odróżnić rodzaj zmiany.",
    ),
    (
        "Skale BI-RADS / TI-RADS / PI-RADS / LI-RADS",
        "Międzynarodowe skale ujednolicające opis badań (odpowiednio: piersi, tarczyca, prostata, wątroba). Nie są gotowym rozpoznaniem, lecz wskazówką dla lekarza, czy zmiana wygląda łagodnie, czy wymaga kontroli albo biopsji.",
    ),
    (
        "SUVmax (w PET-CT)",
        "Liczbowy wskaźnik intensywności wychwytu radioznacznika (najczęściej glukozy FDG) w danym miejscu. Wyższa wartość oznacza większy metabolizm – występuje zarówno w zmianach rozrostowych, jak i w stanach zapalnych czy infekcjach.",
    ),
    (
        "Osteofity / Zmiany zwyrodnieniowe",
        "Drobne wyrośla kostne na brzegach kręgów lub stawów powstające z wiekiem i w wyniku przeciążeń kręgosłupa lub stawów.",
    ),
    (
        "Protruzja / Ekstruzja krążka (wypuklina / przepuklina)",
        "Stopnie uwypuklenia krążka międzykręgowego (dysku) w kręgosłupie. Sama obecność w opisie jest częsta – o znaczeniu decydują objawy pacjenta i ewentualny ucisk na nerwy.",
    ),
    (
        "Bez cech procesu rozrostowego",
        "Korzystny zapis oznaczający, że w badanym obszarze radiolog nie stwierdził zmian podejrzanych o nowotwór.",
    ),
    (
        "Do korelacji klinicznej / Wskazana kontrola",
        "Standardowa wskazówka radiologa, aby lekarz prowadzący zestawił obraz z objawami i wynikami z krwi albo porównał zmianę za kilka miesięcy, żeby upewnić się, że pozostaje stabilna.",
    ),
]

KNOWLEDGE_BASE = {
    "TK": {
        "referral_short": "Skierowanie: TAK (NFZ i prywatnie)",
        "referral_level": "required",
        "referral_details": (
            "Wymagane ZAWSZE – zarówno na NFZ, jak i prywatnie. Tomografia komputerowa wykorzystuje "
            "promieniowanie jonizujące (rentgenowskie), dlatego zgodnie z polskim Prawem atomowym "
            "badanie wykonuje się wyłącznie na podstawie skierowania od lekarza (wyjątkiem są jedynie "
            "stany bezpośredniego zagrożenia życia)."
        ),
        "what_is_it": (
            "Badanie obrazowe wykorzystujące promieniowanie rentgenowskie i komputerową rekonstrukcję "
            "warstwową. Pacjent leży na ruchomym stole, który płynnie przesuwa się przez szeroki, otwarty "
            "pierścień aparatu (gantry). Samo skanowanie trwa zazwyczaj od kilkunastu sekund do kilku minut "
            "i jest całkowicie bezbolesne; przy badaniu z kontrastem podaje się dożylnie środek jodowy "
            "(może wywołać krótkie uczucie ciepła i metaliczny posmak w ustach)."
        ),
        "why_done": [
            "Szybka i dokładna ocena narządów klatki piersiowej, jamy brzusznej, miednicy, głowy oraz kości.",
            "Diagnostyka onkologiczna – ocena stopnia zaawansowania choroby i kontrola skuteczności leczenia.",
            "Pilna diagnostyka urazów, udarów, krwawień wewnętrznych, zatorowości płucnej oraz kamicy nerkowej.",
            "Ocena naczyń krwionośnych (angio-TK), np. tętniaków i zwężeń tętnic.",
        ],
        "contraindications": [
            "Ciąża (bezwzględna ostrożność ze względu na promieniowanie – wykonywane wyłącznie w stanach zagrożenia życia).",
            "Przy badaniu z kontrastem jodowym: ciężka niewydolność nerek (niskie eGFR / podwyższona kreatynina), nadczynność tarczycy nieuregulowana lekami oraz ciężka reakcja alergiczna na kontrast jodowy w przeszłości.",
            "Względnie: bardzo duża masa ciała przekraczająca udźwig stołu aparatu (warto potwierdzić w pracowni).",
        ],
        "glossary": [
            ("Zmiana hipodensyjna / hiperdensyjna", "Obszar ciemniejszy (np. torbiel, tłuszcz) lub jaśniejszy (np. zwapnienie, krew) od otaczającej tkanki."),
            ("Wzmocnienie kontrastowe", "Stopień nasycenia zmiany środkiem kontrastowym – pomaga ocenić jej unaczynienie i charakter."),
            ("Guzek niespecyficzny (np. w płucu)", "Drobna zmiana o niejednoznacznym wyglądzie – bardzo często pozapalna, czasem wymagająca tylko kontrolnego TK po kilku miesiącach."),
            ("Węzły chłonne niepowiększone", "Węzły o prawidłowych wymiarach, bez cech podejrzanych w badaniu."),
            ("Zwapnienia miażdżycowe", "Złogi wapnia w ścianach naczyń krwionośnych (np. aorty) – częste wraz z wiekiem."),
            ("Pola płucne bez zmian ogniskowych", "Prawidłowy obraz miąższu płuc bez guzków i nacieków zapalnych."),
        ],
    },
    "MR": {
        "referral_short": "Skierowanie: NFZ tak / prywatnie nie*",
        "referral_level": "mixed",
        "referral_details": (
            "Na NFZ: skierowanie jest wymagane (zwykle od lekarza specjalisty, w określonych przypadkach "
            "także w ramach diagnostyki onkologicznej lub opieki koordynowanej). Prywatnie: ponieważ "
            "rezonans nie używa promieniowania jonizującego, prawo nie wymaga skierowania na badanie "
            "bez kontrastu – jednak przy podaniu kontrastu wiele pracowni wymaga skierowania lub zlecenia lekarskiego."
        ),
        "what_is_it": (
            "Bezpieczne badanie wykorzystujące silne pole magnetyczne i fale radiowe (bez promieniowania "
            "rentgenowskiego). Pacjent leży nieruchomo na stole wsuwanym do tunelu aparatu. Badanie trwa "
            "zwykle 20–50 minut; aparat wydaje rytmiczne, głośne stukanie, dlatego pacjent dostaje słuchawki "
            "lub zatyczki do uszu oraz gruszkę alarmową do kontaktu z technikiem."
        ),
        "why_done": [
            "Najdokładniejsza ocena tkanek miękkich: mózgu, rdzenia kręgowego i kręgosłupa (dyskopatie, ucisk nerwów).",
            "Diagnostyka stawów (kolano, bark, biodro – łąkotki, więzadła, chrząstka).",
            "Szczegółowa ocena prostaty (mpMR), narządu rodnego, piersi, wątroby, trzustki i dróg żółciowych (MRCP).",
            "Kontrola i monitorowanie chorób neurologicznych (np. stwardnienie rozsiane) oraz onkologicznych.",
        ],
        "contraindications": [
            "Starsze rozruszniki serca, kardiowertery-defibrylatory (ICD), implanty ślimakowe i neurostymulatory niedopuszczone do pola MR (nowoczesne modele warunkowo dopuszczone wymagają paszportu implantu i odpowiedniego trybu).",
            "Metaliczne ciała obce ferromagnetyczne w ciele – szczególnie opiłki metalu w gałce ocznej oraz niektóre starsze klipsy naczyniowe w mózgu.",
            "Względne: I trymestr ciąży (szczególnie unika się podawania kontrastu gadolinowego w całej ciąży), nasilona klaustrofobia, ciężka niewydolność nerek przy podaniu kontrastu.",
        ],
        "glossary": [
            ("Hiperintensywny / Hipointensywny (T1 / T2 / FLAIR)", "Jasny lub ciemny sygnał w konkretnej sekwencji badania – zestawienie kilku sekwencji pozwala odróżnić płyn, tłuszcz, obrzęk i krew."),
            ("Restrykcja dyfuzji (DWI / ADC)", "Ograniczenie ruchu cząsteczek wody w tkance – ważny parametr m.in. w neurologii i onkologii."),
            ("Protruzja / Ekstruzja krążka", "Wypuklina lub przepuklina dysku w kręgosłupie; kluczowe jest to, czy uciska korzenie nerwowe."),
            ("Stenoza kanału kręgowego", "Zwężenie przestrzeni, przez którą przebiega rdzeń kręgowy lub nerwy."),
            ("Obrzęk szpiku kostnego", "Reakcja kości na przeciążenie, uraz lub stan zapalny – widoczna wyraźnie właśnie w MR."),
            ("PI-RADS 1–5 (MR prostaty)", "Skala prawdopodobieństwa obecności istotnej klinicznie zmiany w prostacie (1–2 niskie, 3 niejednoznaczne, 4–5 wymagające konsultacji urologicznej i zwykle biopsji)."),
        ],
    },
    "PET": {
        "referral_short": "Skierowanie: TAK (NFZ i prywatnie)",
        "referral_level": "required",
        "referral_details": (
            "Wymagane ZAWSZE – zarówno na NFZ, jak i prywatnie. Badanie wykorzystuje radiofarmaceutyk "
            "oraz skan tomografii komputerowej (promieniowanie jonizujące). W ramach NFZ obowiązują "
            "ściśle określone wskazania medyczne (głównie onkologiczne, kardiologiczne i neurologiczne), "
            "a skierowanie wystawia lekarz specjalista."
        ),
        "what_is_it": (
            "Zaawansowane badanie medycyny nuklearnej łączące ocenę metabolizmu komórek (PET) z dokładną "
            "anatomią (TK). Najpierw pacjent otrzymuje dożylnie niewielką dawkę radioznacznika (najczęściej "
            "znakowanej glukozy 18F-FDG, rzadziej PSMA, choliny lub FET), następnie odpoczywa w ciszy ok. 60 minut, "
            "aby substancja rozeszła się w organizmie, po czym leży spokojnie w skanerze przez ok. 15–30 minut. "
            "Cała wizyta trwa ok. 2–3 godziny i jest bezbolesna."
        ),
        "why_done": [
            "Wykrywanie ognisk nowotworowych, ocena stopnia zaawansowania choroby i szukanie ewentualnych przerzutów.",
            "Ocena skuteczności chemioterapii, radioterapii lub immunoterapii (czy zmiana przestała być aktywna metabolicznie).",
            "Poszukiwanie wznowy choroby (np. przy rosnących markerach, w tym PET-PSMA w raku prostaty).",
            "Planowanie radioterapii oraz wybrane wskazania neurologiczne i kardiologiczne.",
        ],
        "contraindications": [
            "Ciąża (bezwzględne przeciwwskazanie poza wyjątkowymi sytuacjami ratującymi życie).",
            "Karmienie piersią (wymaga czasowej przerwy w karmieniu – dokładny czas ustala lekarz medycyny nuklearnej).",
            "Względne (dla 18F-FDG): bardzo wysoki, niewyrównany poziom glukozy we krwi w dniu badania (pogarsza jakość obrazu i może wymagać przełożenia badania).",
            "Ograniczenia dotyczące kontrastu jodowego, jeśli protokół obejmuje pełną diagnostyczną część TK z kontrastem.",
        ],
        "glossary": [
            ("SUVmax", "Maksymalny standaryzowany wskaźnik wychwytu znacznika – pokazuje, jak silnie dane miejsce pobiera radioznacznik."),
            ("Wzmożony metabolizm FDG", "Zwiększone zużycie glukozy w danym obszarze; bywa obecne w zmianach nowotworowych, ale także w stanach zapalnych, po zabiegach czy infekcjach."),
            ("Fizjologiczny wychwyt", "Naturalne gromadzenie znacznika w zdrowych narządach (mózg, serce, nerki, pęcherz, jelita) – całkowicie prawidłowe."),
            ("Zmiana metabolicznie nieaktywna", "Zmiana widoczna w TK, która nie wykazuje wzmożonego gromadzenia znacznika (często np. blizna po leczeniu)."),
            ("Skala Deauville (1–5)", "Skala używana głównie w chłoniakach do oceny odpowiedzi na leczenie na tle wychwytu w śródpiersiu i wątrobie."),
            ("Brązowa tkanka tłuszczowa", "Fizjologiczny wychwyt w okolicy szyi i nadobojczyków, który pojawia się, gdy pacjentowi jest zimno przed badaniem."),
        ],
    },
    "SCYNTYGRAFIA": {
        "referral_short": "Skierowanie: TAK (NFZ i prywatnie)",
        "referral_level": "required",
        "referral_details": (
            "Wymagane ZAWSZE – zarówno na NFZ, jak i prywatnie. Scyntygrafia należy do badań "
            "medycyny nuklearnej z użyciem izotopów promieniotwórczych, dlatego zgodnie z Prawem atomowym "
            "wymaga skierowania lekarskiego."
        ),
        "what_is_it": (
            "Obrazowe badanie czynnościowe polegające na dożylnym podaniu śladowej dawki radioznacznika "
            "gromadzącego się w konkretnym narządzie (np. w kościach, tarczycy, nerkach lub mięśniu sercowym). "
            "Po określonym czasie (np. przy kościach po 2–4 godzinach, przy tarczycy po ok. 20 minutach) "
            "gammakamera rejestruje rozkład znacznika. Aparat jest otwarty, badanie jest bezbolesne."
        ),
        "why_done": [
            "Scyntygrafia kości: poszukiwanie zmian przerzutowych, stanów zapalnych kości, ukrytych złamań lub obluzowania protez.",
            "Scyntygrafia tarczycy: ocena czynności guzków („gorące” vs „zimne”) i przyczyn nadczynności tarczycy.",
            "Scyntygrafia nerek (renoscyntygrafia): ocena wydolności każdej nerki z osobna i drożności dróg moczowych.",
            "Scyntygrafia serca (perfuzji mięśnia sercowego): wykrywanie niedokrwienia w chorobie wieńcowej.",
        ],
        "contraindications": [
            "Ciąża (bezwzględne przeciwwskazanie poza wyjątkowymi sytuacjami ratującymi życie).",
            "Karmienie piersią – wymaga czasowej przerwy w karmieniu (długość zależy od użytego izotopu, ustala lekarz).",
            "Po badaniu zaleca się przez ok. 24 godziny ograniczenie bardzo bliskiego kontaktu z małymi dziećmi i kobietami w ciąży oraz picie większej ilości wody.",
        ],
        "glossary": [
            ("Ognisko wzmożonego gromadzenia („gorące”)", "Miejsce o zwiększonym wychwycie znacznika – w kościach może oznaczać m.in. zmiany zwyrodnieniowe, przebyty uraz, stan zapalny lub zmianę rozrostową."),
            ("Ognisko obniżonego wychwytu („zimne”)", "Obszar słabiej gromadzący znacznik (np. guzek „zimny” w tarczycy – wymaga dalszej oceny w USG / biopsji)."),
            ("Zmiany przeciążeniowo-zwyrodnieniowe", "Częsty obraz zwiększonego wychwytu w stawach i kręgosłupie wynikający ze zużycia stawów, a nie choroby nowotworowej."),
            ("Prawidłowy rozkład znacznika", "Symetryczny, typowy obraz fizjologiczny bez podejrzanych ognisk."),
            ("SPECT / SPECT-CT", "Technika warstwowa (trójwymiarowa) poprawiająca dokładność lokalizacji zmian w scyntygrafii."),
        ],
    },
    "RTG": {
        "referral_short": "Skierowanie: TAK (NFZ i prywatnie)",
        "referral_level": "required",
        "referral_details": (
            "Wymagane ZAWSZE – zarówno na NFZ, jak i prywatnie. Zgodnie z Prawem atomowym każde "
            "badanie z użyciem promieniowania rentgenowskiego (poza wyjątkami stomatologicznymi "
            "wykonywanymi w ramach gabinetu lub stanami nagłymi) wymaga skierowania od lekarza."
        ),
        "what_is_it": (
            "Szybkie, bezbolesne badanie wykorzystujące niewielką dawkę promieniowania rentgenowskiego "
            "przechodzącego przez badaną część ciała na detektor cyfrowy. Cała procedura w gabinecie "
            "trwa zaledwie kilka minut; przy RTG klatki piersiowej technik prosi o głęboki wdech i wstrzymanie "
            "oddechu na 2–3 sekundy."
        ),
        "why_done": [
            "Diagnostyka chorób płuc (zapalenie płuc, płyn w opłucnej, gruźlica, badania okresowe do pracy).",
            "Rozpoznawanie złamań, pęknięć, zwichnięć oraz zmian zwyrodnieniowych kości i stawów.",
            "Ocena osi kręgosłupa (skolioza), dolegliwości bólowych pleców i kontroli po zabiegach ortopedycznych.",
            "Pilna ocena jamy brzusznej w kierunku niedrożności lub perforacji.",
        ],
        "contraindications": [
            "Ciąża – unika się wykonywania RTG, zwłaszcza okolic brzucha i miednicy, chyba że korzyść dla matki przewyższa ryzyko (decyduje lekarz, stosuje się maksymalną ochronę).",
            "Brak innych istotnych przeciwwskazań – dawka promieniowania współczesnych aparatów cyfrowych jest bardzo mała.",
        ],
        "glossary": [
            ("Pola płucne bez zmian ogniskowych / naciekowych", "Prawidłowy obraz płuc – brak zapalenia, płynu i guzków."),
            ("Kąty przeponowo-żebrowe wolne", "Brak płynu w jamie opłucnej – prawidłowy obraz."),
            ("Sylwetka serca niepowiększona", "Prawidłowa wielkość serca w zdjęciu klatki piersiowej."),
            ("Zniesienie lordozy / pogłębienie kifozy", "Zmiana naturalnej krzywizny kręgosłupa (często przez napięcie mięśniowe lub wadę postawy)."),
            ("Osteofity i zwężenie szpary stawowej", "Typowe radiologiczne cechy zmian zwyrodnieniowych stawów lub kręgosłupa."),
            ("Bez cech świeżych zmian urazowych", "Na zdjęciu nie widać świeżego złamania ani zwichnięcia."),
        ],
    },
    "USG": {
        "referral_short": "Skierowanie: NFZ tak / prywatnie nie",
        "referral_level": "mixed",
        "referral_details": (
            "Na NFZ: skierowanie jest wymagane (wystawia lekarz POZ lub specjalista). "
            "Prywatnie: skierowanie NIE jest potrzebne – badanie jest całkowicie bezpieczne, "
            "nie wykorzystuje promieniowania i można je wykonać bez skierowania (warto jednak zabrać poprzednie opisy)."
        ),
        "what_is_it": (
            "Bezpieczne, bezbolesne badanie wykorzystujące fale ultradźwiękowe (dźwięki niesłyszalne dla ucha). "
            "Lekarz nakłada na skórę żel przewodzący i przesuwa głowicę po badanej okolicy, oglądając narządy "
            "na ekranie w czasie rzeczywistym. Trwa zwykle 10–25 minut i można je bezpiecznie powtarzać wielokrotnie."
        ),
        "why_done": [
            "Ocena narządów jamy brzusznej (wątroba, pęcherzyk żółciowy, trzustka, śledziona, nerki, pęcherz).",
            "Diagnostyka tarczycy, piersi, węzłów chłonnych, ślinianek, jąder i tkanek miękkich.",
            "Ocena przepływu krwi w żyłach i tętnicach (USG Doppler – zakrzepica, żylaki, zwężenia tętnic szyjnych).",
            "Kontrola ciąży oraz diagnostyka ginekologiczna i ortopedyczna (ścięgna, mięśnie, wysięki w stawach).",
        ],
        "contraindications": [
            "Brak bezwzględnych przeciwwskazań – badanie jest w pełni bezpieczne także w ciąży i u niemowląt.",
            "Przeszkodą miejscową mogą być jedynie rozległe otwarte rany, świeże oparzenia lub opatrunki gipsowe w miejscu przykładania głowicy.",
        ],
        "glossary": [
            ("Bezechowa (anechogenna)", "Czarna na ekranie – typowa dla czystego płynu (np. torbiel prosta, pęcherz moczowy)."),
            ("Hipoechogeniczna / Hiperechogeniczna", "Ciemniejsza lub jaśniejsza od otaczającej tkanki; opisuje strukturę, nie stawia sama w sobie rozpoznania."),
            ("Cień akustyczny", "Ciemna smuga za strukturą silnie odbijającą fale – typowa dla kamieni (np. w pęcherzyku żółciowym lub nerce) i zwapnień."),
            ("Steatoza (stłuszczenie wątroby)", "Zwiększona echogeniczność wątroby spowodowana odkładaniem kropelek tłuszczu – częste i często odwracalne dietą."),
            ("TI-RADS 1–5 (USG tarczycy)", "Skala oceny ryzyka dla guzków tarczycy pomagająca zdecydować, czy guzek wymaga obserwacji, czy biopsji (BAC)."),
            ("Unaczynienie w kolorowym Dopplerze", "Ocena przepływu krwi wewnątrz naczynia lub wokół badanej zmiany."),
        ],
    },
    "MAMMOGRAFIA": {
        "referral_short": "Skierowanie: TAK (poza programem NFZ 45–74)",
        "referral_level": "required",
        "referral_details": (
            "Program profilaktyczny NFZ (kobiety w wieku 45–74 lat, raz na 2 lata): skierowanie NIE jest potrzebne. "
            "W pozostałych przypadkach (mammografia diagnostyczna na NFZ oraz KAŻDA mammografia prywatna): "
            "skierowanie od lekarza jest wymagane prawnie, ponieważ badanie wykorzystuje promieniowanie rentgenowskie."
        ),
        "what_is_it": (
            "Specjalistyczne badanie rentgenowskie piersi wykonywane na cyfrowym mammografie (często z tomosyntezą 3D). "
            "Technik układa pierś na stoliku aparatu i na kilka sekund delikatnie ją uciska płytką dociskową – ucisk "
            "może być chwilowo nieprzyjemny, ale jest niezbędny, aby uzyskać bardzo ostry obraz przy minimalnej dawce "
            "promieniowania. Całe badanie trwa ok. 5–10 minut."
        ),
        "why_done": [
            "Podstawowe badanie przesiewowe pozwalające wykryć raka piersi bardzo wcześnie – nawet na etapie mikrozwapnień niewyczuwalnych w dotyku.",
            "Diagnostyka wyczuwalnych guzków, wciągnięcia skóry lub brodawki, wycieku z brodawki i asymetrii piersi.",
            "Kontrola po przebytym leczeniu chorób piersi.",
        ],
        "contraindications": [
            "Ciąża (promieniowanie jonizujące – u kobiet ciężarnych badaniem z wyboru jest USG piersi).",
            "Karmienie piersią (względne – gruczoł jest bardzo gęsty i mniej czytelny w mammografii; najczęściej preferuje się USG, chyba że lekarz zadecyduje inaczej).",
            "Obecność implantów piersi NIE jest przeciwwskazaniem – wymaga jedynie zgłoszenia technikowi przed badaniem.",
        ],
        "glossary": [
            ("BI-RADS 0", "Wynik niekompletny – potrzebne badanie uzupełniające (np. USG, zdjęcie celowane lub porównanie z poprzednią płytą)."),
            ("BI-RADS 1 / BI-RADS 2", "Wynik prawidłowy (1) lub wyłącznie zmiany ewidentnie łagodne, np. torbiele, stare zwapnienia (2)."),
            ("BI-RADS 3", "Zmiana prawdopodobnie łagodna – zwykle zalecana kontrola po 6 miesiącach dla potwierdzenia stabilności."),
            ("BI-RADS 4 / BI-RADS 5", "Zmiana podejrzana wymagająca weryfikacji tkankowej (biopsji) – decyzję podejmuje lekarz."),
            ("Budowa piersi ACR A / B / C / D", "Określenie proporcji tkanki tłuszczowej (A) do gęstej tkanki gruczołowej (D). Przy gęstych piersiach (C/D) często uzupełnia się diagnostykę o USG."),
            ("Mikrozwapnienia", "Bardzo drobne punkciki wapnia – wiele z nich jest łagodnych, ale ich kształt i skupienie wymagają precyzyjnej oceny radiologa."),
        ],
    },
    "MAMMOGRAFIA_CESM": {
        "referral_short": "Skierowanie: TAK (NFZ i prywatnie)",
        "referral_level": "required",
        "referral_details": (
            "Wymagane ZAWSZE – zarówno na NFZ, jak i prywatnie. Badanie łączy promieniowanie rentgenowskie "
            "z dożylnym podaniem jodowego środka kontrastowego, dlatego musi być zlecone przez lekarza."
        ),
        "what_is_it": (
            "Nowoczesna mammografia spektralna ze wzmocnieniem kontrastowym (CESM / CEM). Dwie minuty przed "
            "wykonaniem zdjęć pacjentka otrzymuje dożylnie jodowy środek kontrastowy, a następnie aparat wykonuje "
            "standardowe projekcje mammograficzne w dwóch energiach promieniowania. Pozwala to uwidocznić nie tylko "
            "strukturę piersi, ale też obszary o wzmożonym unaczynieniu – czułość badania zbliża się do rezonansu piersi."
        ),
        "why_done": [
            "Dokładniejsza diagnostyka bardzo gęstych gruczołowo piersi, w których klasyczna mammografia bywa mniej czytelna.",
            "Wyjaśnienie niejednoznacznych wyników standardowej mammografii lub USG.",
            "Ocena rozległości zmiany przed operacją, monitorowanie odpowiedzi na chemioterapię przedoperacyjną.",
            "Alternatywa dla rezonansu piersi u pacjentek z klaustrofobią lub przeciwwskazaniami do pola MR.",
        ],
        "contraindications": [
            "Ciąża oraz karmienie piersią (względne – wymaga konsultacji lekarskiej).",
            "Alergia na jodowe środki kontrastowe w wywiadzie.",
            "Niewydolność nerek (nieprawidłowa kreatynina / niskie eGFR) oraz niewyrównana nadczynność tarczycy.",
            "Implanty piersi (w wielu pracowniach utrudniają lub uniemożliwiają wykonanie pełnej oceny CESM – wymaga weryfikacji w pracowni).",
        ],
        "glossary": [
            ("Wzmocnienie kontrastowe (enhancement)", "Obszar w piersi, który intensywniej gromadzi kontrast – wskazuje na bogatsze unaczynienie i wymaga oceny w kontekście pozostałych obrazów."),
            ("Wzmocnienie tła (BPE)", "Fizjologiczne, zależne od hormonów i fazy cyklu lekkie wzmocnienie zdrowej tkanki gruczołowej."),
            ("Obrazy niskoenergetyczne (LE)", "Zdjęcia odpowiadające klasycznej cyfrowej mammografii, na których widać m.in. mikrozwapnienia."),
            ("Obrazy zrekombinowane (RC)", "Obrazy pokazujące wyłącznie obszary gromadzące środek kontrastowy po wygaszeniu tła gruczołu."),
            ("BI-RADS 0–6", "Standardowa kategoria oceny końcowej wskazująca lekarzowi dalsze postępowanie (kontrola vs biopsja)."),
        ],
    },
    "BIOPSJA": {
        "referral_short": "Skierowanie: MMG/CEM ZAWSZE TAK; tarczyca NFZ tak / pryw. zalecane",
        "referral_level": "required",
        "referral_details": (
            "Biopsja pod kontrolą mammografii i mammografii z kontrastem (CEM): skierowanie wymagane ZAWSZE "
            "(NFZ i prywatnie – promieniowanie jonizujące i zabieg inwazyjny). Biopsja tarczycy (BAC pod USG): "
            "na NFZ skierowanie jest wymagane; prywatnie zazwyczaj wymagane jest skierowanie lub aktualny opis USG "
            "ze wskazaniem lekarza do nakłucia konkretnego guzka."
        ),
        "what_is_it": (
            "Małoinwazyjny zabieg pobrania komórek (biopsja cienkoigłowa – BAC) lub drobnych wycinków tkanki "
            "(biopsja gruboigłowa / mammotomiczna VAB) z podejrzanej zmiany pod precyzyjną kontrolą obrazu "
            "(USG, mammografii stereotaktycznej lub mammografii z kontrastem). Biopsję piersi wykonuje się w "
            "znieczuleniu miejscowym; biopsja cienkoigłowa tarczycy trwa chwilę i przypomina ukłucie przy pobraniu krwi. "
            "Pobrany materiał trafia do badania mikroskopowego przez patomorfologa."
        ),
        "why_done": [
            "Jednoznaczne rozstrzygnięcie pod mikroskopem, czy widoczna w badaniu obrazowym zmiana ma charakter łagodny, czy wymaga leczenia.",
            "Określenie dokładnego typu komórek i receptorów (np. w piersi), co pozwala lekarzowi dobrać najlepsze, celowane leczenie.",
            "Uniknięcie niepotrzebnej operacji w przypadku zmian łagodnych.",
        ],
        "contraindications": [
            "Ciężkie, niewyrównane zaburzenia krzepnięcia krwi (małopłytkowość, bardzo wysoki INR) oraz brak odpowiedniego przygotowania przy lekach przeciwkrzepliwych (szczególnie przy biopsji gruboigłowej/VAB).",
            "Aktywne, ropne zakażenie skóry w miejscu planowanego wkłucia.",
            "Dla biopsji pod kontrolą MMG/CEM: ciąża (promieniowanie); dodatkowo przy CEM – przeciwwskazania do kontrastu jodowego (niewydolność nerek, alergia na jod).",
        ],
        "glossary": [
            ("Skala Bethesda I–VI (biopsja tarczycy)", "Międzynarodowy system oceny cytologii tarczycy: I – materiał niediagnostyczny, II – zmiana łagodna, III–IV – wynik niejednoznaczny/pęcherzykowy, V–VI – podejrzenie/rozpoznanie nowotworu."),
            ("Kategoria B1–B5 (biopsja piersi)", "Klasyfikacja histopatologiczna wycinków z piersi: B1 – tkanka prawidłowa, B2 – zmiana łagodna, B3 – zmiana o niepewnym potencjale, B4–B5 – zmiana podejrzana/nowotworowa."),
            ("Materiał niediagnostyczny (Bethesda I / B1)", "W próbce było zbyt mało komórek do pewnej oceny (np. sama krew lub płyn) – nie oznacza choroby, ale zwykle wymaga powtórzenia biopsji."),
            ("Znacznik / klips tytanowy", "Mikroskopijny znacznik (ok. 2–3 mm) czasem zakładany po biopsji piersi, aby w przyszłości było wiadomo dokładnie, z którego miejsca pobrano materiał (bezpieczny w MR i na bramkach lotniskowych)."),
            ("Atypia komórkowa", "Komórki o nieprawidłowym wyglądzie wymagające konsultacji lekarskiej i często dokładniejszej oceny."),
        ],
    },
    "KOLONOSKOPIA": {
        "referral_short": "Skierowanie: NFZ tak (poza programem przesiewowym) / pryw. nie",
        "referral_level": "mixed",
        "referral_details": (
            "Na NFZ: wymagane skierowanie lekarskie. Wyjątkiem jest Program Badań Przesiewowych Raka Jelita "
            "Grubego NFZ (bez skierowania dla osób w wieku 50–65 lat lub 40–49 lat, jeśli krewny I stopnia "
            "chorował na raka jelita grubego – o ile nie miały kolonoskopii w ostatnich 10 latach). "
            "Prywatnie: skierowanie nie jest wymagane (kwalifikacja odbywa się przed zabiegiem)."
        ),
        "what_is_it": (
            "Endoskopowe badanie całego jelita grubego za pomocą cienkiego, giętkiego aparatu z miniaturową "
            "kamerą (kolonoskopu). Trwa zwykle 15–40 minut. Podczas tego samego badania lekarz może nie tylko "
            "obejrzeć błonę śluzową, ale też bezboleśnie usunąć polipy (polipektomia) i pobrać drobne wycinki "
            "do badania histopatologicznego. Może być wykonywane w znieczuleniu dożylnym (krótki sen)."
        ),
        "why_done": [
            "Profilaktyka raka jelita grubego – wczesne wykrywanie i jednoczesne usuwanie polipów (z których z czasem może rozwinąć się nowotwór).",
            "Diagnostyka krwawień z dolnego odcinka przewodu pokarmowego, anemii z niedoboru żelaza, przewlekłych biegunek lub zmiany rytmu wypróżnień.",
            "Rozpoznawanie i kontrola chorób zapalnych jelit (choroba Leśniowskiego-Crohna, wrzodziejące zapalenie jelita grubego).",
        ],
        "contraindications": [
            "Podejrzenie perforacji (przedziurawienia) jelita lub ostre zapalenie otrzewnej.",
            "Ciężkie zaostrzenie zapalenia uchyłków lub ostrego zapalenia jelita grubego (ryzyko powikłań).",
            "Świeży zawał serca, ciężka niestabilna niewydolność krążeniowo-oddechowa, nieuregulowane zaburzenia krzepnięcia (zwłaszcza przy planowanym usuwaniu polipów).",
            "Brak prawidłowego oczyszczenia jelita (uniemożliwia wiarygodną ocenę i może wymagać powtórzenia badania).",
        ],
        "glossary": [
            ("Polip", "Drobna wypukłość wyrastająca ze ściany jelita. Większość polipów jest łagodna, ale część (gruczolaki) usuwa się od razu w trakcie badania profilaktycznie."),
            ("Uchyłki jelita grubego", "Drobne kieszonki w ścianie jelita (najczęściej w esicy) – bardzo częste wraz z wiekiem, często bezobjawowe."),
            ("Skala BBPS (np. 3+3+3 = 9/9)", "Boston Bowel Preparation Scale – ocena jakości oczyszczenia trzech odcinków jelita (im wyższa liczba, tym lepiej przygotowane jelito)."),
            ("Guzki krwawnicze (hemoroidy)", "Poszerzone sploty naczyniowe w okolicy odbytu – częsta przyczyna jasnoczerwonej krwi na papierze."),
            ("Wycinki do badania histopatologicznego", "Rutynowo pobierane drobne fragmenty błony śluzowej do oceny mikroskopowej – samo ich pobranie nie przesądza o chorobie."),
        ],
    },
    "GASTROSKOPIA": {
        "referral_short": "Skierowanie: NFZ tak / prywatnie nie",
        "referral_level": "mixed",
        "referral_details": (
            "Na NFZ: wymagane skierowanie od lekarza (POZ lub specjalisty). "
            "Prywatnie: skierowanie nie jest wymagane – przed badaniem przeprowadzana jest krótka kwalifikacja "
            "medyczna (a przy znieczuleniu także kwalifikacja anestezjologiczna)."
        ),
        "what_is_it": (
            "Endoskopowe badanie górnego odcinka przewodu pokarmowego: przełyku, żołądka i dwunastnicy. "
            "Lekarz wprowadza przez usta cienki, giętki gastroskop z kamerą po wcześniejszym znieczuleniu gardła "
            "aerozolem (lub w krótkiej sedacji dożylnej). Samo badanie trwa krótko – zwykle ok. 5–10 minut. "
            "Pozwala wykonać test na Helicobacter pylori i bezboleśnie pobrać wycinki błony śluzowej."
        ),
        "why_done": [
            "Diagnostyka bólów w nadbrzuszu, uporczywej zgagi, refluksu, nudności, trudności w połykaniu.",
            "Wykrywanie choroby wrzodowej żołądka i dwunastnicy, zapaleń błony śluzowej, celiakii oraz zakażenia Helicobacter pylori.",
            "Wyjaśnianie przyczyn niedokrwistości (anemii), niezamierzonej utraty masy ciała lub krwawienia z przewodu pokarmowego.",
        ],
        "contraindications": [
            "Podejrzenie perforacji przewodu pokarmowego lub ciężkie oparzenie chemiczne przełyku w ostrej fazie.",
            "Świeży zawał serca, niestabilna dławica piersiowa, ciężka niewydolność oddechowa lub krążeniowa.",
            "Brak współpracy pacjenta lub brak bycia na czczo (ryzyko zachłyśnięcia treścią pokarmową).",
        ],
        "glossary": [
            ("Rumień / przekrwienie błony śluzowej", "Zaczerwienienie śluzówki świadczące najczęściej o podrażnieniu lub łagodnym stanie zapalnym (gastritis)."),
            ("Nadżerka", "Powierzchowne uszkodzenie błony śluzowej żołądka lub dwunastnicy – płytsze niż wrzód, zwykle dobrze reagujące na leczenie."),
            ("Przepuklina rozworu przełykowego", "Częste anatomiczne przesunięcie górnej części żołądka ku klatce piersiowej, sprzyjające refluksowi i zgadze."),
            ("Test ureazowy (CLO-test) dodatni / ujemny", "Szybki test z wycinka sprawdzający obecność bakterii Helicobacter pylori w żołądku."),
            ("Metaplazja jelitowa / Przełyk Barretta", "Przebudowa nabłonka wynikająca zwykle z wieloletniego refluksu lub zapalenia – wymaga okresowej kontroli gastrologicznej."),
        ],
    },
    "BADANIA_KRWI": {
        "referral_short": "Skierowanie: NFZ tak / prywatnie nie (OGTT często TAK)",
        "referral_level": "mixed",
        "referral_details": (
            "Na NFZ: wymagane skierowanie od lekarza POZ lub specjalisty. Prywatnie: na zdecydowaną większość "
            "badań krwi skierowanie NIE jest potrzebne. Ważny wyjątek: krzywa cukrowa/insulinowa (OGTT 75 g) – "
            "wiele laboratoriów ze względów bezpieczeństwa wymaga skierowania lekarskiego przed podaniem obciążenia glukozą."
        ),
        "what_is_it": (
            "Pobranie niewielkiej objętości krwi żylnej (zwykle z żyły w zgięciu łokciowym) do specjalistycznych "
            "probówek i analiza laboratoryjna parametrów biochemicznych, hematologicznych lub hormonalnych. "
            "Samo pobranie trwa ok. 1–2 minuty (wyjątkiem jest krzywa OGTT trwająca ok. 2–3 godziny z kilkoma pobraniami)."
        ),
        "why_done": [
            "Profilaktyczna ocena ogólnego stanu zdrowia (morfologia, glukoza, lipidogram, nerki, wątroba).",
            "Diagnostyka chorób tarczycy, cukrzycy, insulinooporności, niedokrwistości, zaburzeń hormonalnych i krzepnięcia.",
            "Kwalifikacja przed badaniami z kontrastem (kreatynina/eGFR), zabiegami oraz monitorowanie bezpieczeństwa przyjmowanych leków.",
        ],
        "contraindications": [
            "Brak bezwzględnych przeciwwskazań do standardowego pobrania krwi.",
            "Dla krzywej cukrowej (OGTT): nie wykonuje się jej u osób z już rozpoznaną cukrzycą ani w trakcie ostrej infekcji z gorączką – decyzję podejmuje lekarz.",
            "Należy poinformować pielęgniarkę o skłonności do omdleń (pobranie na leżąco) oraz o przyjmowaniu leków przeciwkrzepliwych (dłuższy ucisk po pobraniu).",
        ],
        "glossary": [
            ("RBC / HGB / HCT / MCV", "Parametry krwinek czerwonych i hemoglobiny – służą do oceny m.in. niedokrwistości (anemii) i nawodnienia."),
            ("WBC / PLT", "Krwinki białe (układ odpornościowy, infekcje) oraz płytki krwi (krzepnięcie)."),
            ("CRP / OB", "Wskaźniki stanu zapalnego w organizmie – nieswoiste, rosną m.in. przy zwykłych infekcjach."),
            ("eGFR / Kreatynina", "Parametry oceniające wydolność filtracyjną nerek – kluczowe m.in. przed podaniem kontrastu w TK/MR/CESM."),
            ("AST / ALT / GGTP / Bilirubina", "Próby wątrobowe odzwierciedlające stan komórek wątroby i dróg żółciowych."),
            ("HbA1c (hemoglobina glikowana)", "Wskaźnik pokazujący średni poziom cukru we krwi z ostatnich ok. 2–3 miesięcy."),
            ("INR / APTT", "Parametry krzepnięcia krwi ważne m.in. przed zabiegami, biopsjami i przy stosowaniu leków przeciwkrzepliwych."),
        ],
    },
    "MARKERY": {
        "referral_short": "Skierowanie: NFZ tak / prywatnie nie",
        "referral_level": "mixed",
        "referral_details": (
            "Na NFZ: wymagane skierowanie (zwykle od lekarza specjalisty / onkologa, w wybranych przypadkach "
            "np. PSA także od lekarza POZ). Prywatnie: skierowanie nie jest wymagane – pamiętaj jednak, "
            "że markery nie zastępują badań obrazowych i zawsze wymagają lekarskiej interpretacji."
        ),
        "what_is_it": (
            "Laboratoryjne badanie z próbki krwi żylnej oznaczające stężenie specyficznych białek lub substancji "
            "(markerów), których poziom może wzrastać w niektórych chorobach nowotworowych, ale również w wielu "
            "łagodnych stanach zapalnych. Samo pobranie przebiega identycznie jak zwykłe badanie krwi."
        ),
        "why_done": [
            "Monitorowanie skuteczności leczenia onkologicznego (czy stężenie markera spada w trakcie terapii).",
            "Obserwacja po zakończonym leczeniu w celu wczesnego wychwycenia ewentualnego nawrotu.",
            "Badanie pomocnicze (obok USG/TK/MR) w diagnostyce wybranych schorzeń – np. PSA w urologii czy CA 125 + HE4 (algorytm ROMA) w ginekologii.",
        ],
        "contraindications": [
            "Brak przeciwwskazań medycznych do pobrania krwi.",
            "Uwaga praktyczna: wykonywanie szerokich paneli markerów „na własną rękę” bez objawów często prowadzi do wyników fałszywie dodatnich (np. przez infekcję, palenie, torbiele czy endometriozę) i niepotrzebnego stresu – dobór markerów najlepiej skonsultować z lekarzem.",
        ],
        "glossary": [
            ("Wynik w zakresie referencyjnym", "Stężenie mieści się w typowej normie laboratorium – nie wyklucza jednak choroby, jeśli są objawy (niektóre nowotwory nie wytwarzają markerów)."),
            ("Wynik fałszywie dodatni", "Podwyższony marker bez choroby nowotworowej – częsty np. przy stanie zapalnym, kamicy, marskości wątroby, paleniu (CEA) czy miesiączce (CA 125)."),
            ("Dynamika / trend markera", "Zmiana stężenia w kolejnych pomiarach w tym samym laboratorium – dla onkologa trend bywa znacznie ważniejszy niż pojedyncza liczba."),
            ("Wskaźnik fPSA / tPSA", "Stosunek wolnego PSA do całkowitego – pomocniczy parametr dla urologa przy lekko podwyższonym PSA."),
            ("Algorytm ROMA", "Wyliczenie łączące markery CA 125 i HE4 z wiekiem/statusem menopauzalnym – służy wyłącznie jako narzędzie pomocnicze dla ginekologa."),
        ],
    },
    "GENETYCZNE": {
        "referral_short": "Skierowanie: NFZ tak / prywatnie nie*",
        "referral_level": "mixed",
        "referral_details": (
            "Na NFZ: wymagane skierowanie (np. do Poradni Genetycznej lub zlecenie w ramach programów "
            "onkologicznych). Prywatnie: na większość testów skierowanie nie jest wymagane, konieczne jest "
            "natomiast podpisanie świadomej zgody na badanie genetyczne (przy złożonych panelach wskazana jest "
            "konsultacja z lekarzem genetykiem)."
        ),
        "what_is_it": (
            "Analiza materiału genetycznego (DNA) pobranego z krwi żylnej lub wymazu z wewnętrznej strony policzka "
            "(rzadziej z wcześniej pobranego wycinka tkanki). W laboratorium sprawdza się obecność określonych zmian "
            "(wariantów) w genach odpowiedzialnych m.in. za dziedziczną predyspozycję do chorób lub odpowiedź na "
            "konkretne leki. Czas oczekiwania na wynik wynosi zwykle od 2 do kilkunastu tygodni."
        ),
        "why_done": [
            "Ocena dziedzicznego ryzyka zachorowania na nowotwory (np. mutacje BRCA1, BRCA2, PALB2, CHEK2, zespół Lyncha) przy obciążonym wywiadzie rodzinnym.",
            "Dobór nowoczesnego leczenia celowanego w onkologii oraz ustalenie indywidualnego planu częstszej profilaktyki.",
            "Diagnostyka chorób dziedzicznych, kardiologicznych, zakrzepowych (trombofilia) i niepłodności.",
        ],
        "contraindications": [
            "Brak przeciwwskazań zdrowotnych do pobrania próbki.",
            "Ważne ograniczenie techniczne: niedawne przetoczenie krwi (ostatnie 2–3 mies.) oraz przebyty kiedykolwiek przeszczep szpiku/komórek krwiotwórczych – mogą wprowadzić DNA dawcy do próbki krwi (wymaga poinformowania laboratorium i doboru właściwego materiału, np. fibroblastów skóry).",
        ],
        "glossary": [
            ("Wariant patogenny / prawdopodobnie patogenny", "Zmiana w genie o udowodnionym związku ze zwiększonym ryzykiem choroby – wymaga omówienia z genetykiem i ustalenia planu profilaktyki lub leczenia."),
            ("VUS (wariant o niepewnym znaczeniu)", "Zmiana w DNA, dla której współczesna nauka nie ma jeszcze jednoznacznych dowodów, czy jest szkodliwa, czy neutralna. Zwykle nie podejmuje się na jej podstawie radykalnych decyzji."),
            ("Wariant łagodny (benign)", "Naturalna różnica genetyczna występująca w populacji, niepowodująca choroby."),
            ("NGS (sekwencjonowanie nowej generacji)", "Nowoczesna metoda pozwalająca odczytać jednocześnie wiele genów z jednej próbki."),
            ("Kariotyp prawidłowy (46,XX / 46,XY)", "Prawidłowa liczba i budowa chromosomów w komórkach."),
        ],
    },
    "EEG": {
        "referral_short": "Skierowanie: NFZ tak / prywatnie nie",
        "referral_level": "mixed",
        "referral_details": (
            "Na NFZ: wymagane skierowanie od lekarza (najczęściej neurologa). "
            "Prywatnie: skierowanie zwykle nie jest wymagane – warto jednak mieć informację od lekarza, "
            "czy badanie ma być wykonane standardowo w czuwaniu, czy po deprywacji snu."
        ),
        "what_is_it": (
            "Nieinwazyjne, całkowicie bezbolesne badanie rejestrujące naturalną aktywność bioelektryczną mózgu. "
            "Technik zakłada na głowę pacjenta specjalny czepek z elektrodami i nakłada odrobinę zmywalnego żelu "
            "przewodzącego. Pacjent leży lub siedzi spokojnie z zamkniętymi oczami przez ok. 20–40 minut; w trakcie "
            "badania wykonuje się proste próby aktywacyjne (otwieranie oczu, głębsze oddychanie, błyski światła)."
        ),
        "why_done": [
            "Diagnostyka padaczki, omdleń, krótkotrwałych utrat przytomności i zaburzeń świadomości.",
            "Ocena przyczyn uporczywych bólów głowy, zaburzeń snu, problemów z pamięcią lub zmian po urazach głowy.",
            "Kontrola skuteczności leczenia neurologicznego.",
        ],
        "contraindications": [
            "Brak bezwzględnych przeciwwskazań – badanie jest bezpieczne w każdym wieku i w ciąży.",
            "Miejscowo: rozległe świeże rany, szwy lub infekcje skóry głowy w miejscu przykładania elektrod.",
            "Przy EEG po deprywacji snu: zakaz prowadzenia pojazdów w dniu badania; przy padaczce schemat czuwania zawsze ustala neurolog.",
        ],
        "glossary": [
            ("Czynność podstawowa alfa", "Prawidłowy rytm fal mózgowych rejestrowany w spokojnym czuwaniu z zamkniętymi oczami."),
            ("Zapis w granicach normy", "Nie stwierdzono nieprawidłowych wyładowań ani zmian patologicznych w trakcie rejestracji."),
            ("Zmiany napadowe / iglice / fale ostre", "Charakterystyczne wzorce elektryczne mogące wiązać się ze skłonnością do napadów – zawsze wymagają zestawienia z objawami przez neurologa."),
            ("Hiperwentylacja (HV) / Fotostymulacja (FS)", "Standardowe próby głębokiego oddychania i błysków lampy wykonywane podczas EEG w celu oceny reaktywności mózgu."),
            ("Artefakty", "Zakłócenia zapisu spowodowane mruganiem, ruchem mięśni czy przełykaniem śliny – nie są chorobą."),
        ],
    },
    "EMG": {
        "referral_short": "Skierowanie: NFZ tak / prywatnie zalecane*",
        "referral_level": "mixed",
        "referral_details": (
            "Na NFZ: wymagane skierowanie od lekarza (najczęściej neurologa, ortopedy lub neurochirurga). "
            "Prywatnie: prawnie skierowanie nie jest wymagane, ale większość pracowni prosi o skierowanie "
            "lub kartę konsultacyjną z dokładnym wskazaniem, które nerwy i mięśnie mają zostać zbadane."
        ),
        "what_is_it": (
            "Badanie oceniające funkcjonowanie nerwów obwodowych (elektroneurografia – ENG) oraz mięśni "
            "(elektromiografia igłowa – EMG). W części ENG na skórę nakleja się elektrody i podaje delikatne, "
            "krótkie impulsy elektryczne (odczuwalne jako mrowienie lub lekkie uszczypnięcie). W części igłowej "
            "lekarz wprowadza do mięśnia bardzo cienką, jednorazową elektrodę igłową, rejestrując pracę mięśnia "
            "w spoczynku i podczas napinania. Badanie trwa zwykle 20–45 minut."
        ),
        "why_done": [
            "Diagnostyka drętwienia, mrowienia i osłabienia rąk lub nóg – m.in. zespołu cieśni nadgarstka i rowka nerwu łokciowego.",
            "Ocena uszkodzeń korzeni nerwowych (rwa kulszowa, dyskopatia), polineuropatii (np. cukrzycowej) i uszkodzeń pourazowych nerwów.",
            "Diagnostyka chorób mięśni (miopatii) oraz zaburzeń złącza nerwowo-mięśniowego (miastenia, tężyczka).",
        ],
        "contraindications": [
            "Rozrusznik serca, kardiowerter-defibrylator (ICD) lub neurostymulator – wymagają bezwzględnego zgłoszenia przed badaniem (unika się stymulacji w pobliżu urządzenia; decyzję podejmuje lekarz wykonujący).",
            "Przy EMG igłowym: ciężkie zaburzenia krzepnięcia krwi lub przyjmowanie leków przeciwkrzepliwych (względne – wymaga oceny lekarza) oraz infekcja/owrzodzenie skóry w miejscu wkłucia.",
            "Obrzęk limfatyczny kończyny po operacji węzłów chłonnych – należy zgłosić lekarzowi przed EMG igłowym.",
        ],
        "glossary": [
            ("Latencja (czas przewodzenia)", "Czas potrzebny na przejście impulsu przez nerw – jej wydłużenie występuje np. w zespole cieśni nadgarstka."),
            ("Prędkość przewodzenia (NCV)", "Szybkość rozchodzenia się impulsu wzdłuż włókien nerwowych; jej spadek wskazuje często na uszkodzenie osłonki (demielinizację)."),
            ("Amplituda odpowiedzi (CMAP / SNAP)", "Siła odpowiedzi mięśnia lub nerwu czuciowego – jej obniżenie może świadczyć o ubytku włókien (uszkodzeniu aksonalnym)."),
            ("Cechy demielinizacji / uszkodzenia aksonalnego", "Określenie, czy problem dotyczy głównie osłonki nerwu (zwykle lepiej rokującej), czy samego wnętrza włókna nerwowego."),
            ("Zapis wysiłkowy prawidłowy / neurogenny / miogenny", "Ocena pracy mięśnia podczas napinania pomagająca odróżnić przyczynę nerwową od pierwotnie mięśniowej."),
        ],
    },
    "POZ": {
        "referral_short": "Skierowanie NIE jest wymagane (bezpłatnie na NFZ po złożeniu deklaracji POZ)",
        "referral_level": "optional",
        "referral_details": (
            "Do lekarza rodzinnego, pielęgniarki i położnej Podstawowej Opieki Zdrowotnej (POZ) skierowanie nie jest potrzebne. "
            "Aby korzystać z bezpłatnych świadczeń w ramach NFZ w wybranej placówce (np. POLMED POZ lub Radomskie Centrum Rodziny), "
            "wystarczy złożyć deklarację wyboru POZ w rejestracji placówki lub online przez Internetowe Konto Pacjenta (IKP)."
        ),
        "what_is_it": (
            "Podstawowa Opieka Zdrowotna (POZ) to pierwszy kontakt pacjenta z systemem ochrony zdrowia — "
            "kompleksowa opieka lekarza rodzinnego (internisty / pediatry), pielęgniarki POZ i położnej POZ w ramach NFZ. "
            "W placówkach takich jak Centra Medyczne POLMED (świadczące usługi POZ) oraz Radomskie Centrum Rodziny "
            "pacjent uzyskuje w jednym miejscu zarówno bieżącą opiekę lekarską i profilaktykę, jak i ścieżkę diagnostyczną "
            "do dalszych badań oraz poradni specjalistycznych."
        ),
        "why_done": [
            "Konsultacje lekarza rodzinnego, internisty i pediatry (wizyty stacjonarne oraz teleporady w ramach NFZ).",
            "Wystawianie e-recept (w tym kontynuacja leczenia przewlekłego), e-skierowań na badania diagnostyczne i do poradni specjalistycznych oraz e-zwolnień (L4).",
            "Badania diagnostyczne z koszyka POZ (m.in. badania laboratoryjne krwi i moczu, EKG, USG, RTG) oraz diagnostyka i leczenie chorób przewlekłych w ramach opieki koordynowanej (zależnie od zakresu danej placówki).",
            "Opieka pielęgniarki POZ: szczepienia ochronne, zastrzyki (iniekcje), opatrunki, zdejmowanie szwów, pomiary ciśnienia i glikemii oraz wizyty środowiskowe.",
            "Opieka położnej POZ: edukacja przedporodowa, opieka nad kobietą w ciąży i połogu, wizyty patronażowe noworodka oraz profilaktyka ginekologiczna.",
            "Bilanse zdrowia dzieci, młodzieży i dorosłych, kwalifikacje do szczepień oraz udział w bezpłatnych programach profilaktycznych NFZ.",
        ],
        "contraindications": [
            "POZ nie zastępuje pomocy ratunkowej w stanach nagłego zagrożenia życia (np. silny ból w klatce piersiowej, nagła duszność, objawy udaru, rozległy uraz) – w takich sytuacjach natychmiast dzwoń pod 112 / 999 lub jedź na SOR.",
            "Poza godzinami pracy poradni POZ (wieczorem, w nocy, w weekendy i święta) przy nagłym zachorowaniu korzystaj z Nocnej i Świątecznej Opieki Zdrowotnej (NiŚOZ).",
        ],
        "glossary": {
            "Deklaracja POZ": "Bezpłatny dokument wyboru lekarza, pielęgniarki i położnej POZ w ramach NFZ – można go złożyć w rejestracji placówki lub przez IKP.",
            "IKP (Internetowe Konto Pacjenta)": "Bezpłatny serwis państwowy (pacjent.gov.pl), w którym sprawdzisz aktywną deklarację POZ, e-recepty, e-skierowania i historię wizyt.",
            "Opieka koordynowana w POZ": "Rozszerzony model opieki nad pacjentami z chorobami przewlekłymi (np. kardiologicznymi, diabetologicznymi, endokrynologicznymi, pulmonologicznymi) obejmujący dodatkowe badania i konsultacje.",
            "Koszyk badań POZ": "Zestaw badań laboratoryjnych i obrazowych (m.in. krew, mocz, EKG, USG, RTG), na które lekarz rodzinny może wystawić bezpłatne skierowanie w ramach NFZ.",
            "Bilans zdrowia": "Okresowe badanie profilaktyczne pozwalające wcześnie wykryć czynniki ryzyka i choroby przewlekłe u dzieci oraz dorosłych.",
        },
    },
}
