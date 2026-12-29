EXAMS = {
    "TK": {
        "name": "Tomografia komputerowa (TK)",
        "short": "TK",
        "icon": "🩻",
        "accent": "#0A84FF",
        "variants": {
            "Z kontrastem": {
                "earlier": [
                    "Wykonaj badanie poziomu kreatyniny i eGFR (zwykle ważne 7–30 dni – sprawdź wymóg pracowni).",
                    "Jeśli przyjmujesz leki przeciwcukrzycowe (np. metforminę), zapytaj lekarza, czy trzeba je czasowo odstawić.",
                    "Zgłoś pracowni wcześniejsze reakcje alergiczne na kontrast jodowy lub choroby tarczycy.",
                ],
                "day_before": [
                    "Pij dużo wody niegazowanej (ok. 1,5–2 litry), żeby dobrze nawodnić nerki.",
                    "Sprawdź dokładną godzinę ostatniego posiłku zaleconą przez pracownię.",
                ],
                "exam_day": [
                    "Pozostań na czczo (zwykle 4–6 godzin bez jedzenia), ale pij czystą wodę niegazowaną.",
                    "Załóż wygodne ubranie bez metalowych elementów w badanej okolicy.",
                    "Po badaniu pij dużo wody przez kolejne 24 godziny, żeby szybciej wypłukać kontrast.",
                ],
                "bring": [
                    "Dowód osobisty i skierowanie (lub kod e-skierowania).",
                    "Aktualny wynik kreatyniny / eGFR.",
                    "Poprzednie wyniki, opisy i płyty CD z badań obrazowych.",
                    "Listę przyjmowanych na stałe leków.",
                ],
                "milestones": {
                    7: "Zrób badanie kreatyniny i sprawdź ważność skierowania.",
                    2: "Upewnij się u lekarza co do przyjmowania leków w dniu badania (np. metforminy).",
                    1: "Zadbaj o dobre nawodnienie – pij wodę niegazowaną przez cały dzień.",
                    0: "Dzień badania TK! Zabierz wynik kreatyniny, dokumenty i poprzednie opisy.",
                },
            },
            "Bez kontrastu": {
                "earlier": [
                    "Nie musisz robić badania kreatyniny ani zmieniać przyjmowanych leków.",
                    "Przygotuj wcześniejszą dokumentację medyczną z badanej okolicy.",
                ],
                "day_before": [
                    "Możesz jeść i pić normalnie, chyba że pracownia przekazała inne zalecenia (np. przy TK jamy brzusznej).",
                ],
                "exam_day": [
                    "Załóż wygodny strój bez metalowych zamków, guzików czy fiszbin w badanej okolicy.",
                    "Przyjdź 15 minut wcześniej na rejestrację.",
                ],
                "bring": [
                    "Dowód osobisty i skierowanie.",
                    "Poprzednie wyniki i płyty z badań obrazowych.",
                ],
                "milestones": {
                    7: "Sprawdź skierowanie i przygotuj poprzednie wyniki badań.",
                    1: "Przygotuj wygodne ubranie bez metalowych elementów.",
                    0: "Dzień badania TK! Zabierz dokumenty i wcześniejsze opisy.",
                },
            },
        },
    },
    "MR": {
        "name": "Rezonans magnetyczny (MR)",
        "short": "MR",
        "icon": "🧲",
        "accent": "#2DD4BF",
        "variants": {
            "Bez kontrastu": {
                "earlier": [
                    "Jeśli masz rozrusznik serca, implant ślimakowy, klipsy naczyniowe, endoprotezę lub opiłki metalu – zdobądź zaświadczenie o dopuszczeniu implantu do pola MR.",
                    "Zgłoś klaustrofobię przy rejestracji, jeśli źle znosisz ciasne pomieszczenia.",
                ],
                "day_before": [
                    "Przygotuj bawełniane ubranie bez zamków, guzików, haftek i metalicznych nici (dres + T-shirt).",
                ],
                "exam_day": [
                    "Zdejmij biżuterię, zegarek, okulary, spinki i wyjmij karty płatnicze z kieszeni.",
                    "Przy badaniu głowy nie nakładaj makijażu ani lakieru do włosów (mogą zawierać drobinki metali).",
                    "Przyjmij stałe leki normalnie, o ile lekarz nie zalecił inaczej.",
                ],
                "bring": [
                    "Dowód osobisty i skierowanie.",
                    "Paszport lub dokumentację wszelkich implantów medycznych.",
                    "Poprzednie opisy i płyty CD z badań.",
                ],
                "milestones": {
                    7: "Masz implanty lub stenty? Sprawdź, czy masz ich dokumentację dopuszczającą do MR.",
                    1: "Przygotuj strój bez metalu (np. dres bez zamków i guzików).",
                    0: "Dzień MR! Zdejmij biżuterię i zegarek, przy badaniu głowy zrezygnuj z makijażu.",
                },
            },
            "Z kontrastem": {
                "earlier": [
                    "Wykonaj badanie kreatyniny / eGFR przed badaniem (zgodnie z wytycznymi pracowni).",
                    "Przygotuj dokumentację wszelkich implantów, rozruszników, stentów lub endoprotez.",
                ],
                "day_before": [
                    "Dobrze się nawadniaj (woda niegazowana).",
                    "Przygotuj wygodne ubranie bez żadnych metalowych dodatków.",
                ],
                "exam_day": [
                    "Pozostań na czczo ok. 2–4 godziny przed badaniem (lub zgodnie z zaleceniem pracowni), pij wodę.",
                    "Zdejmij wszelki metal (biżuteria, zegarek, pasek, klucze) i zrezygnuj z makijażu przy badaniu głowy.",
                ],
                "bring": [
                    "Dowód osobisty i skierowanie.",
                    "Aktualny wynik kreatyniny / eGFR.",
                    "Dokumentację implantów i wcześniejsze wyniki badań.",
                ],
                "milestones": {
                    7: "Zrób badanie kreatyniny i znajdź paszport implantów (jeśli dotyczy).",
                    1: "Pij więcej wody i naszykuj ubranie bez metalowych elementów.",
                    0: "Dzień MR z kontrastem! Zabierz wynik kreatyniny, zdejmij biżuterię.",
                },
            },
        },
    },
    "PET": {
        "name": "PET-CT",
        "short": "PET-CT",
        "icon": "⚛️",
        "accent": "#FF9F0A",
        "variants": {
            "Standardowe 18F-FDG": {
                "earlier": [
                    "Jeśli chorujesz na cukrzycę, skontaktuj się z pracownią PET w sprawie dokładnych godzin podania insuliny lub leków.",
                    "Zbierz całą dokumentację onkologiczną: wypisy, wyniki histopatologii, poprzednie TK/MR/PET.",
                ],
                "day_before": [
                    "Zero intensywnego wysiłku fizycznego przez minimum 24 godziny przed badaniem.",
                    "Unikaj węglowodanów prostych, słodyczy, alkoholu i kofeiny (postaw na lekką dietę białkowo-tłuszczową, jeśli zaleciła ją pracownia).",
                    "Pij dużo czystej wody.",
                ],
                "exam_day": [
                    "Bądź na czczo co najmniej 4–6 godzin (bez jedzenia, gumy do żucia, cukierków i słodzonych napojów).",
                    "Pij wyłącznie czystą, niegazowaną wodę (ok. 0,5–1 litra przed przyjściem).",
                    "Ubierz się ciepło i wygodnie (bez metalu) – wychłodzenie organizmu zaburza obraz badania.",
                    "Zarezerwuj ok. 2–3 godziny pobytu w zakładzie medycyny nuklearnej.",
                ],
                "bring": [
                    "Dowód osobisty i skierowanie.",
                    "Pełną dokumentację medyczną i płyty z wcześniejszych badań.",
                    "Butelkę czystej wody niegazowanej.",
                    "Wynik kreatyniny (jeśli planowany jest również kontrast dożylny w części TK).",
                ],
                "milestones": {
                    7: "Skompletuj dokumentację medyczną i sprawdź, czy pracownia wymaga kreatyniny.",
                    2: "Jeśli masz cukrzycę, potwierdź w pracowni schemat leków na dzień badania.",
                    1: "Bez wysiłku fizycznego i bez alkoholu! Pij dużo czystej wody.",
                    0: "Dzień PET-CT! Bądź na czczo, pij tylko czystą wodę i ubierz się ciepło.",
                },
            },
            "Inny radioznacznik (PSMA / Cholina / FET)": {
                "earlier": [
                    "Przygotowanie zależy od konkretnego radioznacznika – ściśle trzymaj się instrukcji otrzymanej z pracowni.",
                    "Przygotuj pełną dokumentację medyczną i aktualne wyniki badań (np. PSA przy PSMA).",
                ],
                "day_before": [
                    "Zadbaj o prawidłowe nawodnienie organizmu.",
                    "Sprawdź na potwierdzeniu z rejestracji, czy wymagane jest bycie na czczo.",
                ],
                "exam_day": [
                    "Pij czystą wodę niegazowaną zgodnie z zaleceniem pracowni.",
                    "Ubierz się wygodnie, bez metalowych elementów.",
                ],
                "bring": [
                    "Dowód osobisty i skierowanie.",
                    "Aktualne wyniki laboratoryjne i płyty z wcześniejszych badań.",
                    "Wodę niegazowaną.",
                ],
                "milestones": {
                    7: "Zweryfikuj zalecenia dla swojego radioznacznika w pracowni.",
                    1: "Sprawdź godzinę przyjścia i przygotuj całą dokumentację.",
                    0: "Dzień PET-CT! Zabierz dokumenty, poprzednie wyniki i wodę.",
                },
            },
        },
    },
    "SCYNTYGRAFIA": {
        "name": "Scyntygrafia",
        "short": "Scyntygrafia",
        "icon": "✨",
        "accent": "#BF5AF2",
        "variants": {
            "Kości": {
                "earlier": [
                    "Zarezerwuj sobie większość dnia – między podaniem znacznika a skanowaniem mija zwykle 2–4 godziny.",
                    "Przygotuj wcześniejsze wyniki RTG, TK, MR i wypisy ze szpitala.",
                ],
                "day_before": [
                    "Nie ma wymogu bycia na czczo – jedz i przyjmuj leki jak zwykle.",
                ],
                "exam_day": [
                    "Zabierz 1–1,5 litra wody niegazowanej – po podaniu znacznika trzeba dużo pić i często oddawać mocz.",
                    "Bezpośrednio przed wejściem pod gammakamerę opróżnij pęcherz.",
                    "Załóż ubranie bez metalowych części.",
                ],
                "bring": [
                    "Dowód osobisty i skierowanie.",
                    "1,5 l wody niegazowanej.",
                    "Poprzednie wyniki badań obrazowych i dokumentację.",
                ],
                "milestones": {
                    7: "Zaplanuj wolny dzień – badanie z przerwą trwa kilka godzin.",
                    1: "Kup butelkę wody niegazowanej i przygotuj poprzednie wyniki.",
                    0: "Dzień scyntygrafii kości! Zabierz wodę i nie musisz być na czczo.",
                },
            },
            "Tarczycy / Serca / Inna": {
                "earlier": [
                    "Skontaktuj się z zakładem medycyny nuklearnej – przy tarczycy czasem odstawia się preparaty z jodem/hormony, a przy sercu kofeinę (tylko wg decyzji lekarza).",
                ],
                "day_before": [
                    "Przy scyntygrafii serca odstaw kawę, herbatę, colę, czekoladę i napoje energetyczne na 24 h przed badaniem.",
                    "Sprawdź w pracowni, czy Twoje badanie wymaga przyjścia na czczo.",
                ],
                "exam_day": [
                    "Postępuj zgodnie ze szczegółową instrukcją z pracowni dla badanego narządu.",
                    "Zabierz listę leków oraz ewentualny posiłek/wodę, jeśli pracownia o to prosiła.",
                ],
                "bring": [
                    "Dowód osobisty i skierowanie.",
                    "Aktualne wyniki badań (np. TSH, USG, EKG).",
                    "Spis wszystkich przyjmowanych leków.",
                ],
                "milestones": {
                    7: "Potwierdź w pracowni, czy któreś z Twoich leków wymagają czasowej przerwy (decyduje lekarz).",
                    1: "Sprawdź zalecenia dietetyczne (np. zakaz kofeiny przy badaniu serca).",
                    0: "Dzień scyntygrafii! Zabierz skierowanie, listę leków i wyniki badań.",
                },
            },
        },
    },
    "RTG": {
        "name": "Badanie rentgenowskie (RTG)",
        "short": "RTG",
        "icon": "🦴",
        "accent": "#5AC8FA",
        "variants": {
            "Klatka piersiowa / kończyny / zatoki / szyja": {
                "earlier": [
                    "Badanie nie wymaga specjalnego przygotowania ani bycia na czczo.",
                    "Kobiety w wieku rozrodczym: upewnij się, że nie jesteś w ciąży – w razie podejrzenia ciąży koniecznie zgłoś to przed badaniem.",
                ],
                "day_before": [
                    "Możesz jeść, pić i przyjmować stałe leki jak zwykle.",
                    "Przygotuj wygodne ubranie bez metalowych zamków, guzików, cekinów i fiszbin w badanej okolicy.",
                ],
                "exam_day": [
                    "Przed zdjęciem zdejmij biżuterię (łańcuszki, kolczyki, zegarek), okulary oraz metalowe elementy z badanej okolicy.",
                    "Zgłoś technikowi przebyte operacje lub implanty w badanej okolicy.",
                ],
                "bring": [
                    "Dowód osobisty i skierowanie (lub kod e-skierowania).",
                    "Poprzednie zdjęcia, opisy i płyty CD z RTG do porównania.",
                ],
                "milestones": {
                    7: "Sprawdź skierowanie na RTG i znajdź wcześniejsze wyniki/płyty z tej okolicy.",
                    1: "Przygotuj wygodne ubranie bez metalowych dodatków w badanej okolicy.",
                    0: "Dzień RTG! Zabierz skierowanie, dokument tożsamości i poprzednie opisy.",
                },
            },
            "Kręgosłup lędźwiowy / jama brzuszna / miednica": {
                "earlier": [
                    "Do dobrej jakości zdjęcia trzeba ograniczyć ilość gazów w jelitach – zapytaj w aptece lub pracowni o preparat z symetykonem (np. Espumisan) stosowany dzień przed badaniem.",
                    "Kobiety w wieku rozrodczym: przed badaniem wyklucz ciążę (w razie podejrzenia poinformuj technika).",
                ],
                "day_before": [
                    "Zastosuj dietę lekkostrawną: unikaj napojów gazowanych, roślin strączkowych, kapusty, świeżego pieczywa, surowych owoców i warzyw oraz słodyczy.",
                    "Jeśli zalecono, przyjmij preparat odgazowujący (symetykon) zgodnie z ulotką.",
                    "Zjedz lekką kolację nie później niż ok. 18:00–19:00.",
                ],
                "exam_day": [
                    "Pozostań na czczo (zwykle ok. 6 godzin przed badaniem) lub zgodnie z godziną podaną przez pracownię; przyjmij stałe leki, popijając niewielką ilością niegazowanej wody.",
                    "Nie pal papierosów i nie żuj gumy (powodują połykanie powietrza).",
                    "Zadbaj o wypróżnienie przed badaniem i załóż ubranie bez metalowych guzików, zamków i pasków.",
                ],
                "bring": [
                    "Dowód osobisty i skierowanie.",
                    "Poprzednie zdjęcia, opisy i płyty CD z badań tej okolicy.",
                ],
                "milestones": {
                    2: "Zaplanuj lekkostrawny jadłospis na dzień przed RTG (bez napojów gazowanych i wzdymających potraw).",
                    1: "Dieta lekkostrawna, zero napojów gazowanych, ew. preparat z symetykonem wg zaleceń.",
                    0: "Dzień RTG! Bądź na czczo, nie żuj gumy, nie pal i zabierz skierowanie.",
                },
            },
        },
    },
    "USG": {
        "name": "Ultrasonografia (USG)",
        "short": "USG",
        "icon": "📡",
        "accent": "#34C759",
        "variants": {
            "Jama brzuszna / układ moczowy": {
                "earlier": [
                    "Jeśli masz skłonność do wzdęć, możesz po konsultacji z lekarzem/farmaceutą przygotować preparat z symetykonem na dzień przed badaniem.",
                    "Zbierz wcześniejsze opisy USG, TK lub MR jamy brzusznej do porównania.",
                ],
                "day_before": [
                    "Zastosuj dietę lekkostrawną – unikaj potraw smażonych, ciężkostrawnych, kapusty, roślin strączkowych, surowych owoców i napojów gazowanych.",
                    "Zjedz lekką kolację i przyjmij ew. preparat zmniejszający ilość gazów (wg zaleceń pracowni).",
                ],
                "exam_day": [
                    "Bądź na czczo przez min. 6 godzin przed badaniem (nie jedz, nie pij kawy, nie pal papierosów i nie żuj gumy).",
                    "Jeśli oceniany jest pęcherz moczowy, prostata lub narząd rodny: na 1–1,5 godziny przed badaniem wypij ok. 0,5–1 litra niegazowanej wody i nie oddawaj moczu do czasu badania.",
                    "Stałe leki przyjmij zgodnie z zaleceniem lekarza, popijając małym łykiem niegazowanej wody.",
                ],
                "bring": [
                    "Dowód osobisty i skierowanie (jeśli wymagane).",
                    "Poprzednie wyniki i opisy USG, TK, MR oraz wypisy ze szpitala.",
                ],
                "milestones": {
                    2: "Przygotuj wcześniejsze opisy badań i zaplanuj lekkostrawną dietę na dzień przed USG.",
                    1: "Dieta lekkostrawna bez napojów gazowanych i wzdymających potraw.",
                    0: "Dzień USG! Bądź na czczo (min. 6 h), bez gumy i palenia; przy ocenie pęcherza wypij wodę 1 h przed.",
                },
            },
            "Piersi / tarczyca / węzły / Doppler / tkanki miękkie": {
                "earlier": [
                    "Badanie nie wymaga bycia na czczo ani specjalnej diety.",
                    "Przy USG piersi u kobiet miesiączkujących badanie najlepiej zaplanować w 1. fazie cyklu (między 5. a 12. dniem).",
                    "Zbierz wszystkie poprzednie opisy USG, mammografii lub badań laboratoryjnych (np. TSH przy tarczycy).",
                ],
                "day_before": [
                    "Jedz, pij i przyjmuj stałe leki zupełnie normalnie.",
                    "Przygotuj luźne ubranie zapewniające łatwy dostęp do badanej okolicy (np. bluzka bez golfu przy USG tarczycy/szyi).",
                ],
                "exam_day": [
                    "Zdejmij biżuterię z badanej okolicy (np. łańcuszek przy USG szyi/tarczycy).",
                    "Unikaj nakładania tłustych kremów, olejków i balsamów na badaną okolicę tuż przed badaniem.",
                ],
                "bring": [
                    "Dowód osobisty i skierowanie (jeśli wymagane).",
                    "Poprzednie wyniki USG, mammografii lub badań krwi (np. TSH/FT4 przy tarczycy).",
                ],
                "milestones": {
                    7: "Skompletuj wcześniejsze opisy USG i wyniki powiązanych badań do porównania.",
                    1: "Naszykuj wygodne ubranie z łatwym dostępem do badanej okolicy oraz poprzednie opisy.",
                    0: "Dzień USG! Nie musisz być na czczo – zabierz wcześniejsze wyniki badań.",
                },
            },
        },
    },
    "MAMMOGRAFIA": {
        "name": "Mammografia",
        "short": "Mammografia",
        "icon": "🎀",
        "accent": "#FF375F",
        "variants": {
            "Standardowa": {
                "earlier": [
                    "U kobiet miesiączkujących badanie najlepiej zaplanować w pierwszej fazie cyklu (między 5. a 12. dniem) – piersi są wtedy mniej tkliwe.",
                    "Skompletuj wszystkie poprzednie wyniki i płyty CD z mammografii oraz USG piersi – porównanie z wcześniejszymi obrazami jest kluczowe dla radiologa.",
                ],
                "day_before": [
                    "Nie musisz być na czczo – jedz i przyjmuj stałe leki jak zwykle.",
                    "Przygotuj wygodny strój dwuczęściowy (bluzka + spodnie lub spódnica), żeby łatwo rozebrać się od pasa w górę.",
                ],
                "exam_day": [
                    "Nie używaj dezodorantu, antyperspirantu, talku, balsamu, kremu ani perfum w okolicy pach i piersi – drobinki mogą imitować mikrozwapnienia na zdjęciu.",
                    "Przed wejściem do gabinetu zdejmij biżuterię z szyi.",
                    "Zgłoś technikowi przebyte operacje piersi, blizny, wyczuwalne guzki lub podejrzenie ciąży.",
                ],
                "bring": [
                    "Dowód osobisty i skierowanie (jeśli badanie jest poza programem profilaktycznym).",
                    "Poprzednie wyniki, opisy i płyty CD z mammografii oraz USG piersi.",
                ],
                "milestones": {
                    7: "Znajdź poprzednie opisy i płyty CD z mammografii lub USG piersi do porównania.",
                    1: "Przygotuj dwuczęściowy strój i spakuj wcześniejsze wyniki badań piersi.",
                    0: "Dzień mammografii! Nie nakładaj dezodorantu, kremu ani balsamu w okolicy piersi i pach.",
                },
            },
            "Z implantami piersi": {
                "earlier": [
                    "Koniecznie poinformuj rejestrację i technika przed badaniem o obecności implantów – wykonuje się wtedy dodatkowe, delikatniejsze projekcje (technika Eklunda).",
                    "Zbierz wcześniejsze wyniki mammografii, USG lub MR piersi oraz dokumentację implantów.",
                ],
                "day_before": [
                    "Nie musisz być na czczo. Naszykuj wygodne, dwuczęściowe ubranie.",
                ],
                "exam_day": [
                    "Nie nakładaj antyperspirantu, dezodorantu, balsamu, kremu ani pudru na skórę piersi i pod pachami.",
                    "Przypomnij technikowi o implantach bezpośrednio przed rozpoczęciem badania.",
                ],
                "bring": [
                    "Dowód osobisty i skierowanie (jeśli wymagane).",
                    "Poprzednie wyniki, opisy i płyty CD z badań piersi.",
                    "Dokumentację implantów (jeśli ją posiadasz).",
                ],
                "milestones": {
                    7: "Upewnij się, że pracownia wie o implantach i przygotuj poprzednie wyniki badań piersi.",
                    1: "Przygotuj dwuczęściowy strój oraz wcześniejszą dokumentację badań.",
                    0: "Dzień mammografii! Bez dezodorantu i balsamu; przypomnij technikowi o implantach.",
                },
            },
        },
    },
    "MAMMOGRAFIA_CESM": {
        "name": "Mammografia CESM (z kontrastem)",
        "short": "Mammografia CESM",
        "icon": "💧",
        "accent": "#64D2FF",
        "variants": {
            "Ze wzmocnieniem kontrastowym (CESM)": {
                "earlier": [
                    "Wykonaj aktualne badanie poziomu kreatyniny i eGFR (zwykle ważne 7–30 dni – sprawdź wymóg swojej pracowni).",
                    "Jeśli przyjmujesz leki przeciwcukrzycowe (np. metforminę), zapytaj lekarza, czy trzeba je czasowo odstawić.",
                    "Zgłoś pracowni alergię na jodowe środki kontrastowe, choroby nerek lub tarczycy (część pracowni wymaga aktualnego TSH) oraz wyklucz ciążę.",
                    "U kobiet miesiączkujących badanie najlepiej wykonać w 1. fazie cyklu (5.–12. dzień).",
                ],
                "day_before": [
                    "Pij dużo wody niegazowanej (ok. 1,5–2 litry), aby dobrze nawodnić organizm przed podaniem kontrastu.",
                    "Sprawdź zalecaną przez pracownię godzinę ostatniego posiłku.",
                    "Przygotuj wygodny strój dwuczęściowy.",
                ],
                "exam_day": [
                    "Pozostań na czczo (zwykle 4–6 godzin bez jedzenia), ale pij czystą wodę niegazowaną.",
                    "Nie stosuj dezodorantu, antyperspirantu, balsamu, kremu ani talku w okolicy pach i piersi.",
                    "Po podaniu kontrastu i badaniu pozostań na obserwacji w pracowni ok. 30 minut, a przez kolejne 24 godziny pij dużo wody.",
                ],
                "bring": [
                    "Dowód osobisty i skierowanie.",
                    "Aktualny wynik kreatyniny / eGFR (oraz TSH, jeśli pracownia tego wymaga).",
                    "Wszystkie poprzednie wyniki i płyty CD z mammografii, USG i MR piersi.",
                    "Listę przyjmowanych leków oraz małą butelkę wody niegazowanej.",
                ],
                "milestones": {
                    7: "Wykonaj badanie kreatyniny / eGFR i skompletuj poprzednie wyniki badań piersi.",
                    2: "Jeśli bierzesz metforminę lub masz choroby tarczycy/alergię na kontrast – potwierdź zalecenia z lekarzem.",
                    1: "Pij dużo wody niegazowanej (1,5–2 l) i naszykuj dwuczęściowy strój.",
                    0: "Dzień mammografii CESM! Bądź na czczo (pij wodę), bez dezodorantu i kremu; zabierz wynik kreatyniny.",
                },
            },
        },
    },
    "BIOPSJA": {
        "name": "Biopsja pod kontrolą mammografii",
        "short": "Biopsja",
        "icon": "🎯",
        "accent": "#FF9F0A",
        "variants": {
            "Pod kontrolą mammografii (stereotaktyczna / VAB)": {
                "earlier": [
                    "Jeśli przyjmujesz leki rozrzedzające krew (np. Acard/aspiryna, klopidogrel, warfaryna, Eliquis, Xarelto, Pradaxa, heparyna), skonsultuj z lekarzem ewentualną modyfikację lub zamianę na 5–7 dni przed zabiegiem – nigdy nie odstawiaj leków na własną rękę.",
                    "Wykonaj badania krzepnięcia / morfologii (np. INR, APTT, płytki), jeśli pracownia ich wymaga.",
                    "Przygotuj dobrze dopasowany, obcisły biustonosz sportowy (bez fiszbin) – ucisk po biopsji ogranicza powstawanie krwiaka.",
                ],
                "day_before": [
                    "Nie musisz być na czczo – zaplanuj normalne posiłki, chyba że pracownia przekazała inne zalecenia.",
                    "Naszykuj wygodny strój dwuczęściowy oraz dopasowany biustonosz sportowy.",
                ],
                "exam_day": [
                    "Zjedz lekkie śniadanie przed zabiegiem (zmniejsza ryzyko osłabienia podczas procedury) i przyjmij stałe leki zgodnie z ustaleniami lekarza.",
                    "Nie nakładaj dezodorantu, antyperspirantu, kremu ani balsamu na piersi i pod pachy.",
                    "Zabieg wykonuje się w znieczuleniu miejscowym. Po biopsji załóż biustonosz sportowy, unikaj dźwigania i intensywnego wysiłku przez 24–48 godzin oraz nie mocz opatrunku.",
                ],
                "bring": [
                    "Dowód osobisty i skierowanie na biopsję.",
                    "Poprzednie wyniki, opisy i płyty CD z mammografii oraz USG piersi (niezbędne do wyznaczenia zmiany).",
                    "Wyniki badań krwi (morfologia, układ krzepnięcia), jeśli były wymagane.",
                    "Spis przyjmowanych leków oraz obcisły biustonosz sportowy.",
                ],
                "milestones": {
                    7: "Skonsultuj z lekarzem leki przeciwkrzepliwe/aspirynowe i sprawdź, czy pracownia wymaga badań krzepnięcia.",
                    2: "Przygotuj obcisły biustonosz sportowy bez fiszbin oraz wszystkie płyty i opisy z wcześniejszych badań piersi.",
                    1: "Spakuj dokumentację obrazową, skierowanie i biustonosz sportowy; sprawdź godzinę zabiegu.",
                    0: "Dzień biopsji pod kontrolą MMG! Zjedz lekki posiłek, nie używaj dezodorantu ani balsamu i zabierz biustonosz sportowy.",
                },
            },
            "Pod kontrolą mammografii z kontrastem (CEM)": {
                "earlier": [
                    "Wykonaj aktualne badanie kreatyniny / eGFR (ze względu na kontrast jodowy) oraz badania krzepnięcia i morfologii, jeśli zaleciła je pracownia.",
                    "Skonsultuj z lekarzem leki przeciwkrzepliwe/przeciwpłytkowe (zwykle 5–7 dni przed) oraz leki przeciwcukrzycowe z metforminą.",
                    "Zgłoś pracowni wcześniejsze uczulenia na kontrast jodowy, choroby nerek lub tarczycy oraz wyklucz ciążę.",
                    "Przygotuj dobrze dopasowany, obcisły biustonosz sportowy (bez fiszbin) do założenia bezpośrednio po zabiegu.",
                ],
                "day_before": [
                    "Pij dużo wody niegazowanej (ok. 1,5–2 litry), aby dobrze nawodnić nerki przed podaniem kontrastu.",
                    "Zweryfikuj w pracowni dokładną godzinę ostatniego posiłku przed podaniem kontrastu.",
                    "Przygotuj dwuczęściowe ubranie i spakuj biustonosz sportowy.",
                ],
                "exam_day": [
                    "Pozostań na czczo zgodnie z zaleceniem pracowni dla kontrastu (zwykle 4–6 godzin bez jedzenia), pijąc czystą wodę niegazowaną.",
                    "Nie używaj dezodorantu, antyperspirantu, talku, kremu ani balsamu w okolicy piersi i pach.",
                    "Po zabiegu (wykonywanym w znieczuleniu miejscowym) pozostań na obserwacji ok. 30 minut, załóż biustonosz sportowy, pij dużo wody przez 24 godziny i unikaj wysiłku fizycznego oraz moczenia opatrunku przez 24–48 godzin.",
                ],
                "bring": [
                    "Dowód osobisty i skierowanie na biopsję.",
                    "Aktualny wynik kreatyniny / eGFR oraz wyniki krzepnięcia / morfologii (jeśli wymagane).",
                    "Wszystkie poprzednie opisy i płyty CD z mammografii, CESM, USG i MR piersi.",
                    "Spis przyjmowanych leków, butelkę wody niegazowanej i obcisły biustonosz sportowy.",
                ],
                "milestones": {
                    7: "Zrób badania krwi (kreatynina/eGFR, ew. krzepnięcie) i skonsultuj z lekarzem leki przeciwkrzepliwe oraz metforminę.",
                    2: "Przygotuj obcisły biustonosz sportowy oraz komplet wcześniejszych opisów i płyt CD z badań piersi.",
                    1: "Pij dużo wody niegazowanej (1,5–2 l), sprawdź godzinę ostatniego posiłku i spakuj dokumenty.",
                    0: "Dzień biopsji MMG z kontrastem! Na czczo (pij wodę), bez dezodorantu i kremu; zabierz kreatyninę, płyty i biustonosz sportowy.",
                },
            },
        },
    },
    "KOLONOSKOPIA": {
        "name": "Kolonoskopia",
        "short": "Kolonoskopia",
        "icon": "🩺",
        "accent": "#30D158",
        "variants": {
            "W znieczuleniu (sedacja)": {
                "earlier": [
                    "Wykup w aptece przepisany preparat oczyszczający jelito.",
                    "Skonsultuj z lekarzem leki przeciwkrzepliwe, przeciwpłytkowe, insulinę oraz odstawienie preparatów żelaza (często 5–7 dni przed).",
                    "Zorganizuj osobę towarzyszącą do odbioru – po znieczuleniu nie wolno prowadzić samochodu przez 24 godziny.",
                ],
                "day_before": [
                    "Przejdź na dietę płynną (klarowne płyny: woda, słaba herbata, klarowny bulion – bez czerwonych i fioletowych napojów).",
                    "Przyjmij pierwszą dawkę preparatu oczyszczającego ściśle według schematu z ulotki/pracowni.",
                ],
                "exam_day": [
                    "Przyjmij drugą dawkę preparatu (przy schemacie dzielonym) i zakończ picie klarownych płynów na czas wskazany przez anestezjologa (zwykle min. 2–4 h przed badaniem).",
                    "Nie jedz żadnych posiłków stałych, nie żuj gumy, nie pal papierosów.",
                ],
                "bring": [
                    "Dowód osobisty i skierowanie.",
                    "Wyniki badań wymagane do znieczulenia (np. morfologia, INR, elektrolity, EKG – jeśli zlecono).",
                    "Spis przyjmowanych leków i okulary (do podpisania zgody).",
                    "Dane kontaktowe osoby odbierającej po badaniu.",
                ],
                "milestones": {
                    7: "Wykup preparat przeczyszczający i ustal z lekarzem kwestię leków rozrzedzających krew oraz żelaza.",
                    4: "Start diety bezresztkowej: zero pestek, ziaren, maku, pełnoziarnistego pieczywa i surowych warzyw ze skórką.",
                    2: "Potwierdź transport powrotny – po znieczuleniu nie możesz prowadzić auta.",
                    1: "Dieta płynna i pierwsza dawka preparatu oczyszczającego według schematu.",
                    0: "Dzień kolonoskopii! Zakończ picie zgodnie z czasem dla anestezjologa i zabierz wyniki badań.",
                },
            },
            "Bez znieczulenia": {
                "earlier": [
                    "Wykup przepisany preparat do oczyszczenia jelita.",
                    "Skonsultuj z lekarzem leki przeciwkrzepliwe oraz preparaty żelaza.",
                ],
                "day_before": [
                    "Przejdź na klarowną dietę płynną i rozpocznij przyjmowanie preparatu zgodnie ze schematem.",
                ],
                "exam_day": [
                    "Nie jedz pokarmów stałych. Przy schemacie dzielonym wypij poranną dawkę preparatu i zakończ picie min. 2 godziny przed badaniem.",
                ],
                "bring": [
                    "Dowód osobisty i skierowanie.",
                    "Wcześniejsze wyniki endoskopii i spis leków.",
                ],
                "milestones": {
                    7: "Wykup preparat oczyszczający i skonsultuj z lekarzem przyjmowane leki.",
                    4: "Zacznij dietę bez ziaren, pestek, orzechów i owoców ze skórką.",
                    1: "Dieta płynna i start oczyszczania jelita według schematu.",
                    0: "Dzień kolonoskopii! Bądź na czczo i zabierz dokumentację.",
                },
            },
        },
    },
    "GASTROSKOPIA": {
        "name": "Gastroskopia",
        "short": "Gastroskopia",
        "icon": "🔬",
        "accent": "#FF453A",
        "variants": {
            "Bez znieczulenia": {
                "earlier": [
                    "Jeśli przyjmujesz leki przeciwkrzepliwe lub leki na refluks (IPP), zapytaj lekarza kierującego, czy należy je modyfikować.",
                ],
                "day_before": [
                    "Zjedz lekką kolację najpóźniej wieczorem, zgodnie z czasem pozostania na czczo.",
                ],
                "exam_day": [
                    "Bądź na czczo: nie jedz przez min. 6–8 godzin przed badaniem i nie pij płynów na 2–4 godziny przed.",
                    "W dniu badania nie pal papierosów i nie żuj gumy (pobudzają wydzielanie soku żołądkowego).",
                    "Przed samym badaniem wyjmij ruchome protezy zębowe i zdejmij okulary.",
                ],
                "bring": [
                    "Dowód osobisty i skierowanie.",
                    "Poprzednie wyniki gastroskopii i listę leków.",
                ],
                "milestones": {
                    7: "Sprawdź skierowanie i w razie potrzeby skonsultuj leki z lekarzem.",
                    1: "Zjedz lekką kolację i przygotuj dokumenty.",
                    0: "Dzień gastroskopii! Na czczo, bez palenia i bez gumy do żucia.",
                },
            },
            "W znieczuleniu (sedacja)": {
                "earlier": [
                    "Zorganizuj osobę towarzyszącą – po sedacji nie wolno prowadzić samochodu przez 24 godziny.",
                    "Wykonaj ewentualne badania zlecone przed znieczuleniem.",
                ],
                "day_before": [
                    "Zjedz lekką kolację, a przed snem przygotuj dokumentację medyczną.",
                ],
                "exam_day": [
                    "Pozostań całkowicie na czczo (min. 6–8 h bez jedzenia, 4 h bez picia – sprawdź wytyczne anestezjologa).",
                    "Nie pal papierosów i nie żuj gumy.",
                    "Zdejmij biżuterię i wyjmij ruchome protezy zębowe przed wejściem.",
                ],
                "bring": [
                    "Dowód osobisty, skierowanie i spis leków.",
                    "Wyniki badań do znieczulenia (jeśli były wymagane).",
                    "Kontakt do osoby odbierającej po badaniu.",
                ],
                "milestones": {
                    7: "Zaplanuj odbiór po badaniu – po znieczuleniu nie możesz prowadzić auta.",
                    1: "Lekka kolacja i weryfikacja godziny zakończenia picia płynów.",
                    0: "Dzień gastroskopii w znieczuleniu! Bądź na czczo, bez palenia i gumy.",
                },
            },
        },
    },
}
