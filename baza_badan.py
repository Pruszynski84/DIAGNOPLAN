EXAMS = {
    'TK': {
        'name': 'Tomografia komputerowa (TK)',
        'short': 'TK',
        'icon': '\U0001fa7b',
        'accent': '#0A84FF',
        'variants': {
            'Z kontrastem': {
                'earlier': [
                    'Wykonaj badanie poziomu kreatyniny i eGFR (zwykle ważne 7–30 dni – sprawdź wymóg pracowni).',
                    'Jeśli przyjmujesz leki przeciwcukrzycowe (np. metforminę), zapytaj lekarza, czy trzeba je czasowo odstawić.',
                    'Zgłoś pracowni wcześniejsze reakcje alergiczne na kontrast jodowy lub choroby tarczycy.',
                ],
                'day_before': [
                    'Pij dużo wody niegazowanej (ok. 1,5–2 litry), żeby dobrze nawodnić nerki.',
                    'Sprawdź dokładną godzinę ostatniego posiłku zaleconą przez pracownię.',
                ],
                'exam_day': [
                    'Pozostań na czczo (zwykle 4–6 godzin bez jedzenia), ale pij czystą wodę niegazowaną.',
                    'Załóż wygodne ubranie bez metalowych elementów w badanej okolicy.',
                    'Po badaniu pij dużo wody przez kolejne 24 godziny, żeby szybciej wypłukać kontrast.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie (lub kod e-skierowania).',
                    'Aktualny wynik kreatyniny / eGFR.',
                    'Poprzednie wyniki, opisy i płyty CD z badań obrazowych.',
                    'Listę przyjmowanych na stałe leków.',
                ],
                'milestones': {
                    7: 'Zrób badanie kreatyniny i sprawdź ważność skierowania.',
                    2: 'Upewnij się u lekarza co do przyjmowania leków w dniu badania (np. metforminy).',
                    1: 'Zadbaj o dobre nawodnienie – pij wodę niegazowaną przez cały dzień.',
                    0: 'Dzień badania TK! Zabierz wynik kreatyniny, dokumenty i poprzednie opisy.',
                },
                'card_title': 'Z kontrastem',
                'card_desc': 'Wymaga kreatyniny i nawodnienia',
                'icon_id': 'contrast_yes',
            },
            'Bez kontrastu': {
                'earlier': [
                    'Nie musisz robić badania kreatyniny ani zmieniać przyjmowanych leków.',
                    'Przygotuj wcześniejszą dokumentację medyczną z badanej okolicy.',
                ],
                'day_before': [
                    'Możesz jeść i pić normalnie, chyba że pracownia przekazała inne zalecenia (np. przy TK jamy brzusznej).',
                ],
                'exam_day': [
                    'Załóż wygodny strój bez metalowych zamków, guzików czy fiszbin w badanej okolicy.',
                    'Przyjdź 15 minut wcześniej na rejestrację.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    'Poprzednie wyniki i płyty z badań obrazowych.',
                ],
                'milestones': {
                    7: 'Sprawdź skierowanie i przygotuj poprzednie wyniki badań.',
                    1: 'Przygotuj wygodne ubranie bez metalowych elementów.',
                    0: 'Dzień badania TK! Zabierz dokumenty i wcześniejsze opisy.',
                },
                'card_title': 'Bez kontrastu',
                'card_desc': 'Bez środka kontrastowego i kreatyniny',
                'icon_id': 'contrast_no',
            },
        },
    },
    'MR': {
        'name': 'Rezonans magnetyczny (MR)',
        'short': 'MR',
        'icon': '🧲',
        'accent': '#2DD4BF',
        'variants': {
            'Bez kontrastu': {
                'earlier': [
                    'Jeśli masz rozrusznik serca, implant ślimakowy, klipsy naczyniowe, endoprotezę lub opiłki metalu – zdobądź zaświadczenie o dopuszczeniu implantu do pola MR.',
                    'Zgłoś klaustrofobię przy rejestracji, jeśli źle znosisz ciasne pomieszczenia.',
                ],
                'day_before': [
                    'Przygotuj bawełniane ubranie bez zamków, guzików, haftek i metalicznych nici (dres + T-shirt).',
                ],
                'exam_day': [
                    'Zdejmij biżuterię, zegarek, okulary, spinki i wyjmij karty płatnicze z kieszeni.',
                    'Przy badaniu głowy nie nakładaj makijażu ani lakieru do włosów (mogą zawierać drobinki metali).',
                    'Przyjmij stałe leki normalnie, o ile lekarz nie zalecił inaczej.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    'Paszport lub dokumentację wszelkich implantów medycznych.',
                    'Poprzednie opisy i płyty CD z badań.',
                ],
                'milestones': {
                    7: 'Masz implanty lub stenty? Sprawdź, czy masz ich dokumentację dopuszczającą do MR.',
                    1: 'Przygotuj strój bez metalu (np. dres bez zamków i guzików).',
                    0: 'Dzień MR! Zdejmij biżuterię i zegarek, przy badaniu głowy zrezygnuj z makijażu.',
                },
                'card_title': 'Bez kontrastu',
                'card_desc': 'Bez kreatyniny, strój bez metalu',
                'icon_id': 'contrast_no',
            },
            'Z kontrastem': {
                'earlier': [
                    'Wykonaj badanie kreatyniny / eGFR przed badaniem (zgodnie z wytycznymi pracowni).',
                    'Przygotuj dokumentację wszelkich implantów, rozruszników, stentów lub endoprotez.',
                ],
                'day_before': [
                    'Dobrze się nawadniaj (woda niegazowana).',
                    'Przygotuj wygodne ubranie bez żadnych metalowych dodatków.',
                ],
                'exam_day': [
                    'Pozostań na czczo ok. 2–4 godziny przed badaniem (lub zgodnie z zaleceniem pracowni), pij wodę.',
                    'Zdejmij wszelki metal (biżuteria, zegarek, pasek, klucze) i zrezygnuj z makijażu przy badaniu głowy.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    'Aktualny wynik kreatyniny / eGFR.',
                    'Dokumentację implantów i wcześniejsze wyniki badań.',
                ],
                'milestones': {
                    7: 'Zrób badanie kreatyniny i znajdź paszport implantów (jeśli dotyczy).',
                    1: 'Pij więcej wody i naszykuj ubranie bez metalowych elementów.',
                    0: 'Dzień MR z kontrastem! Zabierz wynik kreatyniny, zdejmij biżuterię.',
                },
                'card_title': 'Z kontrastem',
                'card_desc': 'Wymaga kreatyniny i nawodnienia',
                'icon_id': 'contrast_yes',
            },
        },
    },
    'PET': {
        'name': 'PET-CT',
        'short': 'PET-CT',
        'icon': '⚛️',
        'accent': '#FF9F0A',
        'variants': {
            'Standardowe 18F-FDG': {
                'earlier': [
                    'Jeśli chorujesz na cukrzycę, skontaktuj się z pracownią PET w sprawie dokładnych godzin podania insuliny lub leków.',
                    'Zbierz całą dokumentację onkologiczną: wypisy, wyniki histopatologii, poprzednie TK/MR/PET.',
                ],
                'day_before': [
                    'Zero intensywnego wysiłku fizycznego przez minimum 24 godziny przed badaniem.',
                    'Unikaj węglowodanów prostych, słodyczy, alkoholu i kofeiny (postaw na lekką dietę białkowo-tłuszczową, jeśli zaleciła ją pracownia).',
                    'Pij dużo czystej wody.',
                ],
                'exam_day': [
                    'Bądź na czczo co najmniej 4–6 godzin (bez jedzenia, gumy do żucia, cukierków i słodzonych napojów).',
                    'Pij wyłącznie czystą, niegazowaną wodę (ok. 0,5–1 litra przed przyjściem).',
                    'Ubierz się ciepło i wygodnie (bez metalu) – wychłodzenie organizmu zaburza obraz badania.',
                    'Zarezerwuj ok. 2–3 godziny pobytu w zakładzie medycyny nuklearnej.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    'Pełną dokumentację medyczną i płyty z wcześniejszych badań.',
                    'Butelkę czystej wody niegazowanej.',
                    'Wynik kreatyniny (jeśli planowany jest również kontrast dożylny w części TK).',
                ],
                'milestones': {
                    7: 'Skompletuj dokumentację medyczną i sprawdź, czy pracownia wymaga kreatyniny.',
                    2: 'Jeśli masz cukrzycę, potwierdź w pracowni schemat leków na dzień badania.',
                    1: 'Bez wysiłku fizycznego i bez alkoholu! Pij dużo czystej wody.',
                    0: 'Dzień PET-CT! Bądź na czczo, pij tylko czystą wodę i ubierz się ciepło.',
                },
                'card_title': 'Standardowe 18F-FDG',
                'card_desc': 'Na czczo, bez wysiłku, ciepły strój',
                'icon_id': 'pet_fdg',
            },
            'Inny radioznacznik (PSMA / Cholina / FET)': {
                'earlier': [
                    'Przygotowanie zależy od konkretnego radioznacznika – ściśle trzymaj się instrukcji otrzymanej z pracowni.',
                    'Przygotuj pełną dokumentację medyczną i aktualne wyniki badań (np. PSA przy PSMA).',
                ],
                'day_before': [
                    'Zadbaj o prawidłowe nawodnienie organizmu.',
                    'Sprawdź na potwierdzeniu z rejestracji, czy wymagane jest bycie na czczo.',
                ],
                'exam_day': [
                    'Pij czystą wodę niegazowaną zgodnie z zaleceniem pracowni.',
                    'Ubierz się wygodnie, bez metalowych elementów.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    'Aktualne wyniki laboratoryjne i płyty z wcześniejszych badań.',
                    'Wodę niegazowaną.',
                ],
                'milestones': {
                    7: 'Zweryfikuj zalecenia dla swojego radioznacznika w pracowni.',
                    1: 'Sprawdź godzinę przyjścia i przygotuj całą dokumentację.',
                    0: 'Dzień PET-CT! Zabierz dokumenty, poprzednie wyniki i wodę.',
                },
                'card_title': 'Inny radioznacznik',
                'card_desc': 'PSMA, Cholina, FET – wg pracowni',
                'icon_id': 'pet_other',
            },
        },
    },
    'SCYNTYGRAFIA': {
        'name': 'Scyntygrafia',
        'short': 'Scyntygrafia',
        'icon': '✨',
        'accent': '#BF5AF2',
        'variants': {
            'Kości': {
                'earlier': [
                    'Zarezerwuj sobie większość dnia – między podaniem znacznika a skanowaniem mija zwykle 2–4 godziny.',
                    'Przygotuj wcześniejsze wyniki RTG, TK, MR i wypisy ze szpitala.',
                ],
                'day_before': [
                    'Nie ma wymogu bycia na czczo – jedz i przyjmuj leki jak zwykle.',
                ],
                'exam_day': [
                    'Zabierz 1–1,5 litra wody niegazowanej – po podaniu znacznika trzeba dużo pić i często oddawać mocz.',
                    'Bezpośrednio przed wejściem pod gammakamerę opróżnij pęcherz.',
                    'Załóż ubranie bez metalowych części.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    '1,5 l wody niegazowanej.',
                    'Poprzednie wyniki badań obrazowych i dokumentację.',
                ],
                'milestones': {
                    7: 'Zaplanuj wolny dzień – badanie z przerwą trwa kilka godzin.',
                    1: 'Kup butelkę wody niegazowanej i przygotuj poprzednie wyniki.',
                    0: 'Dzień scyntygrafii kości! Zabierz wodę i nie musisz być na czczo.',
                },
                'card_title': 'Scyntygrafia kości',
                'card_desc': 'Nie na czczo, dużo wody do picia',
                'icon_id': 'scyn_bones',
            },
            'Tarczycy / Serca / Inna': {
                'earlier': [
                    'Skontaktuj się z zakładem medycyny nuklearnej – przy tarczycy czasem odstawia się preparaty z jodem/hormony, a przy sercu kofeinę (tylko wg decyzji lekarza).',
                ],
                'day_before': [
                    'Przy scyntygrafii serca odstaw kawę, herbatę, colę, czekoladę i napoje energetyczne na 24 h przed badaniem.',
                    'Sprawdź w pracowni, czy Twoje badanie wymaga przyjścia na czczo.',
                ],
                'exam_day': [
                    'Postępuj zgodnie ze szczegółową instrukcją z pracowni dla badanego narządu.',
                    'Zabierz listę leków oraz ewentualny posiłek/wodę, jeśli pracownia o to prosiła.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    'Aktualne wyniki badań (np. TSH, USG, EKG).',
                    'Spis wszystkich przyjmowanych leków.',
                ],
                'milestones': {
                    7: 'Potwierdź w pracowni, czy któreś z Twoich leków wymagają czasowej przerwy (decyduje lekarz).',
                    1: 'Sprawdź zalecenia dietetyczne (np. zakaz kofeiny przy badaniu serca).',
                    0: 'Dzień scyntygrafii! Zabierz skierowanie, listę leków i wyniki badań.',
                },
                'card_title': 'Tarczyca / Serce / Inna',
                'card_desc': 'Weryfikacja leków lub brak kofeiny',
                'icon_id': 'scyn_organ',
            },
        },
    },
    'RTG': {
        'name': 'Badanie rentgenowskie (RTG)',
        'short': 'RTG',
        'icon': '🦴',
        'accent': '#5AC8FA',
        'variants': {
            'Klatka piersiowa / kończyny / zatoki / szyja': {
                'earlier': [
                    'Badanie nie wymaga specjalnego przygotowania ani bycia na czczo.',
                    'Kobiety w wieku rozrodczym: upewnij się, że nie jesteś w ciąży – w razie podejrzenia ciąży koniecznie zgłoś to przed badaniem.',
                ],
                'day_before': [
                    'Możesz jeść, pić i przyjmować stałe leki jak zwykle.',
                    'Przygotuj wygodne ubranie bez metalowych zamków, guzików, cekinów i fiszbin w badanej okolicy.',
                ],
                'exam_day': [
                    'Przed zdjęciem zdejmij biżuterię (łańcuszki, kolczyki, zegarek), okulary oraz metalowe elementy z badanej okolicy.',
                    'Zgłoś technikowi przebyte operacje lub implanty w badanej okolicy.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie (lub kod e-skierowania).',
                    'Poprzednie zdjęcia, opisy i płyty CD z RTG do porównania.',
                ],
                'milestones': {
                    7: 'Sprawdź skierowanie na RTG i znajdź wcześniejsze wyniki/płyty z tej okolicy.',
                    1: 'Przygotuj wygodne ubranie bez metalowych dodatków w badanej okolicy.',
                    0: 'Dzień RTG! Zabierz skierowanie, dokument tożsamości i poprzednie opisy.',
                },
                'card_title': 'Klatka / Kończyny / Szyja',
                'card_desc': 'Bez specjalnego przygotowania',
                'icon_id': 'rtg_chest',
            },
            'Kręgosłup lędźwiowy / jama brzuszna / miednica': {
                'earlier': [
                    'Do dobrej jakości zdjęcia trzeba ograniczyć ilość gazów w jelitach – zapytaj w aptece lub pracowni o preparat z symetykonem (np. Espumisan) stosowany dzień przed badaniem.',
                    'Kobiety w wieku rozrodczym: przed badaniem wyklucz ciążę (w razie podejrzenia poinformuj technika).',
                ],
                'day_before': [
                    'Zastosuj dietę lekkostrawną: unikaj napojów gazowanych, roślin strączkowych, kapusty, świeżego pieczywa, surowych owoców i warzyw oraz słodyczy.',
                    'Jeśli zalecono, przyjmij preparat odgazowujący (symetykon) zgodnie z ulotką.',
                    'Zjedz lekką kolację nie później niż ok. 18:00–19:00.',
                ],
                'exam_day': [
                    'Pozostań na czczo (zwykle ok. 6 godzin przed badaniem) lub zgodnie z godziną podaną przez pracownię; przyjmij stałe leki, popijając niewielką ilością niegazowanej wody.',
                    'Nie pal papierosów i nie żuj gumy (powodują połykanie powietrza).',
                    'Zadbaj o wypróżnienie przed badaniem i załóż ubranie bez metalowych guzików, zamków i pasków.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    'Poprzednie zdjęcia, opisy i płyty CD z badań tej okolicy.',
                ],
                'milestones': {
                    2: 'Zaplanuj lekkostrawny jadłospis na dzień przed RTG (bez napojów gazowanych i wzdymających potraw).',
                    1: 'Dieta lekkostrawna, zero napojów gazowanych, ew. preparat z symetykonem wg zaleceń.',
                    0: 'Dzień RTG! Bądź na czczo, nie żuj gumy, nie pal i zabierz skierowanie.',
                },
                'card_title': 'Kręgosłup L-S / Brzuch',
                'card_desc': 'Dieta lekkostrawna i odgazowanie',
                'icon_id': 'rtg_spine',
            },
        },
    },
    'USG': {
        'name': 'Ultrasonografia (USG)',
        'short': 'USG',
        'icon': '📡',
        'accent': '#34C759',
        'variants': {
            'Jama brzuszna / układ moczowy': {
                'earlier': [
                    'Jeśli masz skłonność do wzdęć, możesz po konsultacji z lekarzem/farmaceutą przygotować preparat z symetykonem na dzień przed badaniem.',
                    'Zbierz wcześniejsze opisy USG, TK lub MR jamy brzusznej do porównania.',
                ],
                'day_before': [
                    'Zastosuj dietę lekkostrawną – unikaj potraw smażonych, ciężkostrawnych, kapusty, roślin strączkowych, surowych owoców i napojów gazowanych.',
                    'Zjedz lekką kolację i przyjmij ew. preparat zmniejszający ilość gazów (wg zaleceń pracowni).',
                ],
                'exam_day': [
                    'Bądź na czczo przez min. 6 godzin przed badaniem (nie jedz, nie pij kawy, nie pal papierosów i nie żuj gumy).',
                    'Jeśli oceniany jest pęcherz moczowy, prostata lub narząd rodny: na 1–1,5 godziny przed badaniem wypij ok. 0,5–1 litra niegazowanej wody i nie oddawaj moczu do czasu badania.',
                    'Stałe leki przyjmij zgodnie z zaleceniem lekarza, popijając małym łykiem niegazowanej wody.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie (jeśli wymagane).',
                    'Poprzednie wyniki i opisy USG, TK, MR oraz wypisy ze szpitala.',
                ],
                'milestones': {
                    2: 'Przygotuj wcześniejsze opisy badań i zaplanuj lekkostrawną dietę na dzień przed USG.',
                    1: 'Dieta lekkostrawna bez napojów gazowanych i wzdymających potraw.',
                    0: 'Dzień USG! Bądź na czczo (min. 6 h), bez gumy i palenia; przy ocenie pęcherza wypij wodę 1 h przed.',
                },
                'card_title': 'Brzuch / Układ moczowy',
                'card_desc': 'Na czczo min. 6 h, pełny pęcherz',
                'icon_id': 'usg_abdomen',
            },
            'Piersi / tarczyca / węzły / Doppler / tkanki miękkie': {
                'earlier': [
                    'Badanie nie wymaga bycia na czczo ani specjalnej diety.',
                    'Przy USG piersi u kobiet miesiączkujących badanie najlepiej zaplanować w 1. fazie cyklu (między 5. a 12. dniem).',
                    'Zbierz wszystkie poprzednie opisy USG, mammografii lub badań laboratoryjnych (np. TSH przy tarczycy).',
                ],
                'day_before': [
                    'Jedz, pij i przyjmuj stałe leki zupełnie normalnie.',
                    'Przygotuj luźne ubranie zapewniające łatwy dostęp do badanej okolicy (np. bluzka bez golfu przy USG tarczycy/szyi).',
                ],
                'exam_day': [
                    'Zdejmij biżuterię z badanej okolicy (np. łańcuszek przy USG szyi/tarczycy).',
                    'Unikaj nakładania tłustych kremów, olejków i balsamów na badaną okolicę tuż przed badaniem.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie (jeśli wymagane).',
                    'Poprzednie wyniki USG, mammografii lub badań krwi (np. TSH/FT4 przy tarczycy).',
                ],
                'milestones': {
                    7: 'Skompletuj wcześniejsze opisy USG i wyniki powiązanych badań do porównania.',
                    1: 'Naszykuj wygodne ubranie z łatwym dostępem do badanej okolicy oraz poprzednie opisy.',
                    0: 'Dzień USG! Nie musisz być na czczo – zabierz wcześniejsze wyniki badań.',
                },
                'card_title': 'Piersi / Tarczyca / Doppler',
                'card_desc': 'Nie na czczo, zabierz stare opisy',
                'icon_id': 'usg_superficial',
            },
        },
    },
    'MAMMOGRAFIA': {
        'name': 'Mammografia',
        'short': 'Mammografia',
        'icon': '🎀',
        'accent': '#FF375F',
        'variants': {
            'Standardowa': {
                'earlier': [
                    'U kobiet miesiączkujących badanie najlepiej zaplanować w pierwszej fazie cyklu (między 5. a 12. dniem) – piersi są wtedy mniej tkliwe.',
                    'Skompletuj wszystkie poprzednie wyniki i płyty CD z mammografii oraz USG piersi – porównanie z wcześniejszymi obrazami jest kluczowe dla radiologa.',
                ],
                'day_before': [
                    'Nie musisz być na czczo – jedz i przyjmuj stałe leki jak zwykle.',
                    'Przygotuj wygodny strój dwuczęściowy (bluzka + spodnie lub spódnica), żeby łatwo rozebrać się od pasa w górę.',
                ],
                'exam_day': [
                    'Nie używaj dezodorantu, antyperspirantu, talku, balsamu, kremu ani perfum w okolicy pach i piersi – drobinki mogą imitować mikrozwapnienia na zdjęciu.',
                    'Przed wejściem do gabinetu zdejmij biżuterię z szyi.',
                    'Zgłoś technikowi przebyte operacje piersi, blizny, wyczuwalne guzki lub podejrzenie ciąży.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie (jeśli badanie jest poza programem profilaktycznym).',
                    'Poprzednie wyniki, opisy i płyty CD z mammografii oraz USG piersi.',
                ],
                'milestones': {
                    7: 'Znajdź poprzednie opisy i płyty CD z mammografii lub USG piersi do porównania.',
                    1: 'Przygotuj dwuczęściowy strój i spakuj wcześniejsze wyniki badań piersi.',
                    0: 'Dzień mammografii! Nie nakładaj dezodorantu, kremu ani balsamu w okolicy piersi i pach.',
                },
                'card_title': 'Standardowa',
                'card_desc': 'Bez dezodorantu, 5.–12. dzień cyklu',
                'icon_id': 'mmg_std',
            },
            'Z implantami piersi': {
                'earlier': [
                    'Koniecznie poinformuj rejestrację i technika przed badaniem o obecności implantów – wykonuje się wtedy dodatkowe, delikatniejsze projekcje (technika Eklunda).',
                    'Zbierz wcześniejsze wyniki mammografii, USG lub MR piersi oraz dokumentację implantów.',
                ],
                'day_before': [
                    'Nie musisz być na czczo. Naszykuj wygodne, dwuczęściowe ubranie.',
                ],
                'exam_day': [
                    'Nie nakładaj antyperspirantu, dezodorantu, balsamu, kremu ani pudru na skórę piersi i pod pachami.',
                    'Przypomnij technikowi o implantach bezpośrednio przed rozpoczęciem badania.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie (jeśli wymagane).',
                    'Poprzednie wyniki, opisy i płyty CD z badań piersi.',
                    'Dokumentację implantów (jeśli ją posiadasz).',
                ],
                'milestones': {
                    7: 'Upewnij się, że pracownia wie o implantach i przygotuj poprzednie wyniki badań piersi.',
                    1: 'Przygotuj dwuczęściowy strój oraz wcześniejszą dokumentację badań.',
                    0: 'Dzień mammografii! Bez dezodorantu i balsamu; przypomnij technikowi o implantach.',
                },
                'card_title': 'Z implantami piersi',
                'card_desc': 'Delikatne projekcje (technika Eklunda)',
                'icon_id': 'mmg_implant',
            },
        },
    },
    'MAMMOGRAFIA_CESM': {
        'name': 'Mammografia CESM (z kontrastem)',
        'short': 'Mammografia CESM',
        'icon': '💧',
        'accent': '#64D2FF',
        'variants': {
            'Ze wzmocnieniem kontrastowym (CESM)': {
                'earlier': [
                    'Wykonaj aktualne badanie poziomu kreatyniny i eGFR (zwykle ważne 7–30 dni – sprawdź wymóg swojej pracowni).',
                    'Jeśli przyjmujesz leki przeciwcukrzycowe (np. metforminę), zapytaj lekarza, czy trzeba je czasowo odstawić.',
                    'Zgłoś pracowni alergię na jodowe środki kontrastowe, choroby nerek lub tarczycy (część pracowni wymaga aktualnego TSH) oraz wyklucz ciążę.',
                    'U kobiet miesiączkujących badanie najlepiej wykonać w 1. fazie cyklu (5.–12. dzień).',
                ],
                'day_before': [
                    'Pij dużo wody niegazowanej (ok. 1,5–2 litry), aby dobrze nawodnić organizm przed podaniem kontrastu.',
                    'Sprawdź zalecaną przez pracownię godzinę ostatniego posiłku.',
                    'Przygotuj wygodny strój dwuczęściowy.',
                ],
                'exam_day': [
                    'Pozostań na czczo (zwykle 4–6 godzin bez jedzenia), ale pij czystą wodę niegazowaną.',
                    'Nie stosuj dezodorantu, antyperspirantu, balsamu, kremu ani talku w okolicy pach i piersi.',
                    'Po podaniu kontrastu i badaniu pozostań na obserwacji w pracowni ok. 30 minut, a przez kolejne 24 godziny pij dużo wody.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    'Aktualny wynik kreatyniny / eGFR (oraz TSH, jeśli pracownia tego wymaga).',
                    'Wszystkie poprzednie wyniki i płyty CD z mammografii, USG i MR piersi.',
                    'Listę przyjmowanych leków oraz małą butelkę wody niegazowanej.',
                ],
                'milestones': {
                    7: 'Wykonaj badanie kreatyniny / eGFR i skompletuj poprzednie wyniki badań piersi.',
                    2: 'Jeśli bierzesz metforminę lub masz choroby tarczycy/alergię na kontrast – potwierdź zalecenia z lekarzem.',
                    1: 'Pij dużo wody niegazowanej (1,5–2 l) i naszykuj dwuczęściowy strój.',
                    0: 'Dzień mammografii CESM! Bądź na czczo (pij wodę), bez dezodorantu i kremu; zabierz wynik kreatyniny.',
                },
                'card_title': 'Mammografia z kontrastem (CESM)',
                'card_desc': 'Kreatynina/eGFR, na czczo, bez kosmetyków',
                'icon_id': 'contrast_yes',
            },
        },
    },
    'BIOPSJA': {
        'name': 'Biopsja',
        'short': 'Biopsja',
        'icon': '🎯',
        'accent': '#FF9F0A',
        'variants': {
            'Biopsja tarczycy (BAC pod kontrolą USG)': {
                'earlier': [
                    'Jeśli przyjmujesz leki przeciwkrzepliwe lub przeciwpłytkowe (np. warfaryna, acenokumarol, Eliquis, Xarelto, Pradaxa, klopidogrel), skonsultuj się z lekarzem kierującym – przy biopsji cienkoigłowej często nie ma potrzeby ich odstawiania, ale decyzję podejmuje lekarz (czasem prosi o aktualny INR).',
                    'Przygotuj wszystkie poprzednie opisy USG tarczycy (z wymiarami i lokalizacją zmian) oraz wyniki hormonów tarczycy (TSH, FT3, FT4).',
                ],
                'day_before': [
                    'Nie musisz być na czczo – jedz i przyjmuj stałe leki jak zwykle.',
                    'Przygotuj wygodną bluzkę lub koszulę z szerokim dekoltem (bez golfu, wysokiej stójki ani szalika), żeby łatwo odsłonić szyję.',
                ],
                'exam_day': [
                    'Zjedz lekki posiłek przed zabiegiem – zmniejsza to ryzyko zawrotów głowy lub omdlenia.',
                    'Zdejmij biżuterię z szyi (łańcuszki, naszyjniki), a długie włosy zwiąż z tyłu głowy.',
                    'Nie nakładaj tłustych kremów ani olejków na skórę szyi. Podczas wkłucia nie przełykaj śliny i nie rozmawiaj (lekarz dokładnie powie kiedy).',
                    'Po zabiegu przyciśnij miejsce wkłucia przez kilkanaście minut; zazwyczaj można od razu wrócić do codziennych zajęć i prowadzić samochód, unikając jedynie dużego wysiłku tego dnia.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie na biopsję tarczycy.',
                    'Poprzednie opisy i zdjęcia z USG tarczycy (niezbędne do wskazania guzka).',
                    'Aktualne wyniki TSH / FT3 / FT4 oraz INR (jeśli lekarz zalecił).',
                    'Spis przyjmowanych na stałe leków.',
                ],
                'milestones': {
                    7: 'Jeśli bierzesz leki rozrzedzające krew, potwierdź u lekarza zalecenia przed biopsją tarczycy i znajdź opisy USG.',
                    1: 'Przygotuj koszulę/bluzkę z odkrytą szyją (bez golfu) oraz dokumentację USG tarczycy.',
                    0: 'Dzień biopsji tarczycy! Zjedz lekki posiłek, zdejmij biżuterię z szyi i zabierz poprzednie opisy USG.',
                },
                'card_title': 'Biopsja tarczycy',
                'card_desc': 'BAC pod USG, lekki posiłek, bez golfu',
                'icon_id': 'bio_thyroid',
            },
            'Biopsja piersi pod kontrolą mammografii (stereotaktyczna / VAB)': {
                'earlier': [
                    'Jeśli przyjmujesz leki rozrzedzające krew (np. Acard/aspiryna, klopidogrel, warfaryna, Eliquis, Xarelto, Pradaxa, heparyna), skonsultuj z lekarzem ewentualną modyfikację lub zamianę na 5–7 dni przed zabiegiem – nigdy nie odstawiaj leków na własną rękę.',
                    'Wykonaj badania krzepnięcia / morfologii (np. INR, APTT, płytki), jeśli pracownia ich wymaga.',
                    'Przygotuj dobrze dopasowany, obcisły biustonosz sportowy (bez fiszbin) – ucisk po biopsji ogranicza powstawanie krwiaka.',
                ],
                'day_before': [
                    'Nie musisz być na czczo – zaplanuj normalne posiłki, chyba że pracownia przekazała inne zalecenia.',
                    'Naszykuj wygodny strój dwuczęściowy oraz dopasowany biustonosz sportowy.',
                ],
                'exam_day': [
                    'Zjedz lekkie śniadanie przed zabiegiem (zmniejsza ryzyko osłabienia podczas procedury) i przyjmij stałe leki zgodnie z ustaleniami lekarza.',
                    'Nie nakładaj dezodorantu, antyperspirantu, kremu ani balsamu na piersi i pod pachy.',
                    'Zabieg wykonuje się w znieczuleniu miejscowym. Po biopsji załóż biustonosz sportowy, unikaj dźwigania i intensywnego wysiłku przez 24–48 godzin oraz nie mocz opatrunku.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie na biopsję.',
                    'Poprzednie wyniki, opisy i płyty CD z mammografii oraz USG piersi (niezbędne do wyznaczenia zmiany).',
                    'Wyniki badań krwi (morfologia, układ krzepnięcia), jeśli były wymagane.',
                    'Spis przyjmowanych leków oraz obcisły biustonosz sportowy.',
                ],
                'milestones': {
                    7: 'Skonsultuj z lekarzem leki przeciwkrzepliwe/aspirynowe i sprawdź, czy pracownia wymaga badań krzepnięcia.',
                    2: 'Przygotuj obcisły biustonosz sportowy bez fiszbin oraz wszystkie płyty i opisy z wcześniejszych badań piersi.',
                    1: 'Spakuj dokumentację obrazową, skierowanie i biustonosz sportowy; sprawdź godzinę zabiegu.',
                    0: 'Dzień biopsji pod kontrolą MMG! Zjedz lekki posiłek, nie używaj dezodorantu ani balsamu i zabierz biustonosz sportowy.',
                },
                'card_title': 'Biopsja piersi (MMG)',
                'card_desc': 'Stereotaktyczna / VAB, biustonosz sportowy',
                'icon_id': 'bio_breast',
            },
            'Biopsja piersi pod kontrolą mammografii z kontrastem (CEM)': {
                'earlier': [
                    'Wykonaj aktualne badanie kreatyniny / eGFR (ze względu na kontrast jodowy) oraz badania krzepnięcia i morfologii, jeśli zaleciła je pracownia.',
                    'Skonsultuj z lekarzem leki przeciwkrzepliwe/przeciwpłytkowe (zwykle 5–7 dni przed) oraz leki przeciwcukrzycowe z metforminą.',
                    'Zgłoś pracowni wcześniejsze uczulenia na kontrast jodowy, choroby nerek lub tarczycy oraz wyklucz ciążę.',
                    'Przygotuj dobrze dopasowany, obcisły biustonosz sportowy (bez fiszbin) do założenia bezpośrednio po zabiegu.',
                ],
                'day_before': [
                    'Pij dużo wody niegazowanej (ok. 1,5–2 litry), aby dobrze nawodnić nerki przed podaniem kontrastu.',
                    'Zweryfikuj w pracowni dokładną godzinę ostatniego posiłku przed podaniem kontrastu.',
                    'Przygotuj dwuczęściowe ubranie i spakuj biustonosz sportowy.',
                ],
                'exam_day': [
                    'Pozostań na czczo zgodnie z zaleceniem pracowni dla kontrastu (zwykle 4–6 godzin bez jedzenia), pijąc czystą wodę niegazowaną.',
                    'Nie używaj dezodorantu, antyperspirantu, talku, kremu ani balsamu w okolicy piersi i pach.',
                    'Po zabiegu (wykonywanym w znieczuleniu miejscowym) pozostań na obserwacji ok. 30 minut, załóż biustonosz sportowy, pij dużo wody przez 24 godziny i unikaj wysiłku fizycznego oraz moczenia opatrunku przez 24–48 godzin.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie na biopsję.',
                    'Aktualny wynik kreatyniny / eGFR oraz wyniki krzepnięcia / morfologii (jeśli wymagane).',
                    'Wszystkie poprzednie opisy i płyty CD z mammografii, CESM, USG i MR piersi.',
                    'Spis przyjmowanych leków, butelkę wody niegazowanej i obcisły biustonosz sportowy.',
                ],
                'milestones': {
                    7: 'Zrób badania krwi (kreatynina/eGFR, ew. krzepnięcie) i skonsultuj z lekarzem leki przeciwkrzepliwe oraz metforminę.',
                    2: 'Przygotuj obcisły biustonosz sportowy oraz komplet wcześniejszych opisów i płyt CD z badań piersi.',
                    1: 'Pij dużo wody niegazowanej (1,5–2 l), sprawdź godzinę ostatniego posiłku i spakuj dokumenty.',
                    0: 'Dzień biopsji MMG z kontrastem! Na czczo (pij wodę), bez dezodorantu i kremu; zabierz kreatyninę, płyty i biustonosz sportowy.',
                },
                'card_title': 'Biopsja piersi z kontrastem',
                'card_desc': 'CEM – kreatynina, na czczo i kontrast',
                'icon_id': 'bio_breast_contrast',
            },
        },
    },
    'KOLONOSKOPIA': {
        'name': 'Kolonoskopia',
        'short': 'Kolonoskopia',
        'icon': '🩺',
        'accent': '#30D158',
        'variants': {
            'W znieczuleniu (sedacja)': {
                'earlier': [
                    'Wykup w aptece przepisany preparat oczyszczający jelito.',
                    'Skonsultuj z lekarzem leki przeciwkrzepliwe, przeciwpłytkowe, insulinę oraz odstawienie preparatów żelaza (często 5–7 dni przed).',
                    'Zorganizuj osobę towarzyszącą do odbioru – po znieczuleniu nie wolno prowadzić samochodu przez 24 godziny.',
                ],
                'day_before': [
                    'Przejdź na dietę płynną (klarowne płyny: woda, słaba herbata, klarowny bulion – bez czerwonych i fioletowych napojów).',
                    'Przyjmij pierwszą dawkę preparatu oczyszczającego ściśle według schematu z ulotki/pracowni.',
                ],
                'exam_day': [
                    'Przyjmij drugą dawkę preparatu (przy schemacie dzielonym) i zakończ picie klarownych płynów na czas wskazany przez anestezjologa (zwykle min. 2–4 h przed badaniem).',
                    'Nie jedz żadnych posiłków stałych, nie żuj gumy, nie pal papierosów.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    'Wyniki badań wymagane do znieczulenia (np. morfologia, INR, elektrolity, EKG – jeśli zlecono).',
                    'Spis przyjmowanych leków i okulary (do podpisania zgody).',
                    'Dane kontaktowe osoby odbierającej po badaniu.',
                ],
                'milestones': {
                    7: 'Wykup preparat przeczyszczający i ustal z lekarzem kwestię leków rozrzedzających krew oraz żelaza.',
                    4: 'Start diety bezresztkowej: zero pestek, ziaren, maku, pełnoziarnistego pieczywa i surowych warzyw ze skórką.',
                    2: 'Potwierdź transport powrotny – po znieczuleniu nie możesz prowadzić auta.',
                    1: 'Dieta płynna i pierwsza dawka preparatu oczyszczającego według schematu.',
                    0: 'Dzień kolonoskopii! Zakończ picie zgodnie z czasem dla anestezjologa i zabierz wyniki badań.',
                },
                'card_title': 'W znieczuleniu (sedacja)',
                'card_desc': 'Wymagany odbiór, zakaz jazdy autem',
                'icon_id': 'anesthesia_yes',
            },
            'Bez znieczulenia': {
                'earlier': [
                    'Wykup przepisany preparat do oczyszczenia jelita.',
                    'Skonsultuj z lekarzem leki przeciwkrzepliwe oraz preparaty żelaza.',
                ],
                'day_before': [
                    'Przejdź na klarowną dietę płynną i rozpocznij przyjmowanie preparatu zgodnie ze schematem.',
                ],
                'exam_day': [
                    'Nie jedz pokarmów stałych. Przy schemacie dzielonym wypij poranną dawkę preparatu i zakończ picie min. 2 godziny przed badaniem.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    'Wcześniejsze wyniki endoskopii i spis leków.',
                ],
                'milestones': {
                    7: 'Wykup preparat oczyszczający i skonsultuj z lekarzem przyjmowane leki.',
                    4: 'Zacznij dietę bez ziaren, pestek, orzechów i owoców ze skórką.',
                    1: 'Dieta płynna i start oczyszczania jelita według schematu.',
                    0: 'Dzień kolonoskopii! Bądź na czczo i zabierz dokumentację.',
                },
                'card_title': 'Bez znieczulenia',
                'card_desc': 'Oczyszczenie jelita, szybszy powrót',
                'icon_id': 'anesthesia_no',
            },
        },
    },
    'GASTROSKOPIA': {
        'name': 'Gastroskopia',
        'short': 'Gastroskopia',
        'icon': '🔬',
        'accent': '#FF453A',
        'variants': {
            'Bez znieczulenia': {
                'earlier': [
                    'Jeśli przyjmujesz leki przeciwkrzepliwe lub leki na refluks (IPP), zapytaj lekarza kierującego, czy należy je modyfikować.',
                ],
                'day_before': [
                    'Zjedz lekką kolację najpóźniej wieczorem, zgodnie z czasem pozostania na czczo.',
                ],
                'exam_day': [
                    'Bądź na czczo: nie jedz przez min. 6–8 godzin przed badaniem i nie pij płynów na 2–4 godziny przed.',
                    'W dniu badania nie pal papierosów i nie żuj gumy (pobudzają wydzielanie soku żołądkowego).',
                    'Przed samym badaniem wyjmij ruchome protezy zębowe i zdejmij okulary.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    'Poprzednie wyniki gastroskopii i listę leków.',
                ],
                'milestones': {
                    7: 'Sprawdź skierowanie i w razie potrzeby skonsultuj leki z lekarzem.',
                    1: 'Zjedz lekką kolację i przygotuj dokumenty.',
                    0: 'Dzień gastroskopii! Na czczo, bez palenia i bez gumy do żucia.',
                },
                'card_title': 'Bez znieczulenia',
                'card_desc': 'Na czczo 6–8 h, znieczulenie gardła',
                'icon_id': 'anesthesia_no',
            },
            'W znieczuleniu (sedacja)': {
                'earlier': [
                    'Zorganizuj osobę towarzyszącą – po sedacji nie wolno prowadzić samochodu przez 24 godziny.',
                    'Wykonaj ewentualne badania zlecone przed znieczuleniem.',
                ],
                'day_before': [
                    'Zjedz lekką kolację, a przed snem przygotuj dokumentację medyczną.',
                ],
                'exam_day': [
                    'Pozostań całkowicie na czczo (min. 6–8 h bez jedzenia, 4 h bez picia – sprawdź wytyczne anestezjologa).',
                    'Nie pal papierosów i nie żuj gumy.',
                    'Zdejmij biżuterię i wyjmij ruchome protezy zębowe przed wejściem.',
                ],
                'bring': [
                    'Dowód osobisty, skierowanie i spis leków.',
                    'Wyniki badań do znieczulenia (jeśli były wymagane).',
                    'Kontakt do osoby odbierającej po badaniu.',
                ],
                'milestones': {
                    7: 'Zaplanuj odbiór po badaniu – po znieczuleniu nie możesz prowadzić auta.',
                    1: 'Lekka kolacja i weryfikacja godziny zakończenia picia płynów.',
                    0: 'Dzień gastroskopii w znieczuleniu! Bądź na czczo, bez palenia i gumy.',
                },
                'card_title': 'W znieczuleniu (sedacja)',
                'card_desc': 'Na czczo, wymagana osoba towarzysząca',
                'icon_id': 'anesthesia_yes',
            },
        },
    },
    'BADANIA_KRWI': {
        'name': 'Badania z krwi',
        'short': 'Badania z krwi',
        'icon': '🩸',
        'accent': '#E11D48',
        'variants': {
            'Podstawowe (morfologia, glukoza, lipidogram, wątroba, nerki)': {
                'earlier': [
                    'Jeśli przyjmujesz witaminy, suplementy lub leki mogące wpływać na wyniki, ustal z lekarzem, czy w dniu badania zażyć je przed czy po pobraniu.',
                    'W razie oznaczenia lipidogramu (cholesterol, trójglicerydy) zachowaj normalną dietę przez kilka dni przed badaniem, bez nagłych głodówek i bez obfitych uczt.',
                ],
                'day_before': [
                    'Unikaj alkoholu oraz ciężkiego wysiłku fizycznego przez 24 godziny przed pobraniem (wysiłek podnosi m.in. AST, ALT, CK i leukocyty).',
                    'Zjedz lekką, nietłustą kolację najpóźniej 10–12 godzin przed porannym pobraniem (szczególnie ważne dla lipidogramu i glukozy).',
                ],
                'exam_day': [
                    'Zgłoś się rano (najlepiej między 7:00 a 10:00), będąc 8–12 godzin na czczo – bez jedzenia, kawy, herbaty, gumy do żucia i palenia papierosów.',
                    'Rano przed pobraniem wypij 1 szklankę czystej, niegazowanej wody – ułatwia to pobranie krwi i nie zaburza wyników.',
                    'Przed wejściem do gabinetu odpocznij spokojnie w pozycji siedzącej przez 10–15 minut.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie (jeśli badanie jest na zlecenie lekarza).',
                    'Małą przekąskę i wodę do zjedzenia od razu po pobraniu.',
                ],
                'milestones': {
                    2: 'Sprawdź listę badań na skierowaniu i zaplanuj pobranie w godzinach porannych (7:00–10:00).',
                    1: 'Bez alkoholu i ciężkiego treningu! Zjedz lekką kolację ok. 12 godzin przed pobraniem.',
                    0: 'Dzień badania krwi! Na czczo (wypij szklankę czystej wody), bez kawy i papierosów przed pobraniem.',
                },
                'card_title': 'Podstawowe',
                'card_desc': 'Morfologia, glukoza, lipidy, nerki',
                'icon_id': 'blood_basic',
            },
            'Tarczyca (TSH, FT3, FT4, anty-TPO, anty-TG)': {
                'earlier': [
                    'Odstaw suplementy zawierające wysokie dawki biotyny (witamina B7 – często w preparatach na włosy, skórę i paznokcie) na 48–72 godziny przed pobraniem – biotyna potrafi silnie zafałszować wyniki badań tarczycy!',
                    'Ustal z endokrynologiem kwestię porannej tabletki lewotyroksyny (np. Euthyrox, Letrox) – standardowo krew pobiera się PRZED przyjęciem porannej dawki leku (tabletkę bierze się zaraz po wyjściu z gabinetu).',
                ],
                'day_before': [
                    'Unikaj alkoholu, intensywnego wysiłku fizycznego oraz nieprzespanej nocy – stres i brak snu wpływają na poziom TSH.',
                    'Zjedz lekką kolację wieczorem.',
                ],
                'exam_day': [
                    'Zgłoś się wcześnie rano (TSH podlega rytmowi dobowemu – najlepiej badać zawsze o podobnej porze między 7:00 a 9:30).',
                    'Bądź na czczo (wypij szklankę czystej wody niegazowanej) i zabierz ze sobą poranną dawkę leku na tarczycę, aby przyjąć ją po pobraniu (jeśli lekarz nie zalecił inaczej).',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    'Poranną tabletkę lewotyroksyny (jeśli zażywasz) i wodę do popicia po pobraniu.',
                    'Poprzednie wyniki tarczycy do porównania.',
                ],
                'milestones': {
                    3: 'Jeśli bierzesz suplementy z biotyną (włosy/paznokcie), przerwij je na 48–72 h przed badaniem tarczycy.',
                    1: 'Wyśpij się dobrze i przygotuj poranną tabletkę na tarczycę do wzięcia po pobraniu (wg zaleceń lekarza).',
                    0: 'Dzień badań tarczycy! Rano na czczo, wypij wodę; tabletkę z lewotyroksyną weź po pobraniu (o ile lekarz nie zalecił inaczej).',
                },
                'card_title': 'Tarczyca',
                'card_desc': 'TSH, FT3, FT4 – uwaga na biotynę i lek',
                'icon_id': 'blood_thyroid',
            },
            'Krzywa cukrowa / insulinowa (OGTT)': {
                'earlier': [
                    'Przez 3 dni przed testem stosuj zwykłą, normalną dietę (nie ograniczaj sztucznie węglowodanów i nie stosuj głodówek – to zafałszuje krzywą!).',
                    'Sprawdź w punkcie pobrań, czy glukozę 75 g trzeba kupić wcześniej w aptece, czy zapewnia ją laboratorium.',
                    'Skonsultuj z lekarzem, czy w dniu testu przyjąć leki wpływające na glikemię (np. metforminę).',
                ],
                'day_before': [
                    'Unikaj alkoholu i intensywnego wysiłku fizycznego przez 24 godziny przed testem.',
                    'Zjedz kolację tak, aby rano być dokładnie 8–12 godzin na czczo (nie dłużej niż 14 godzin).',
                ],
                'exam_day': [
                    'Przyjdź wcześnie rano na czczo (możesz wypić kilka łyków czystej wody). Zarezerwuj sobie 2–3 godziny pobytu na miejscu.',
                    'Po pierwszym pobraniu i wypiciu roztworu glukozy (w ciągu 5 minut) musisz SIEDZIEĆ spokojnie w poczekalni przez cały czas trwania testu – nie wolno chodzić na zakupy/spacery, jeść, palić papierosów ani pić kawy.',
                    'Nie dodawaj cytryny do glukozy bez zgody punktu pobrań (część laboratoriów nie dopuszcza dodatków).',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie (konieczne przy OGTT).',
                    '75 g glukozy z apteki (jeśli punkt jej nie zapewnia) oraz wodę niegazowaną.',
                    'Książkę/słuchawki na 2 godziny siedzenia i kanapkę do zjedzenia po ostatnim pobraniu.',
                ],
                'milestones': {
                    3: 'Utrzymuj normalną dietę (bez głodówek i cięcia węglowodanów) oraz sprawdź, czy musisz kupić 75 g glukozy w aptece.',
                    1: 'Bez alkoholu i wysiłku! Ostatni posiłek zjedz 8–12 godzin przed porannym pobraniem.',
                    0: 'Dzień krzywej OGTT! Na czczo, zarezerwuj 2–3 godziny spokojnego siedzenia w punkcie pobrań i zabierz przekąskę na później.',
                },
                'card_title': 'Krzywa OGTT',
                'card_desc': 'Glukoza 75 g, 2–3 h w spoczynku',
                'icon_id': 'blood_ogtt',
            },
            'Hormony płciowe, prolaktyna i kortyzol': {
                'earlier': [
                    'U kobiet miesiączkujących sprawdź dokładnie z lekarzem wymagany dzień cyklu (np. FSH, LH, estradiol zwykle w 2.–5. dniu cyklu; progesteron ok. 7 dni przed spodziewaną miesiączką).',
                    'Jeśli przyjmujesz leki hormonalne lub suplementy z wysoką biotyną, skonsultuj z lekarzem termin pobrania (biotynę zwykle odstawia się 48–72 h przed).',
                ],
                'day_before': [
                    'Przy prolaktynie przez 24 godziny przed badaniem unikaj stresu, intensywnego wysiłku fizycznego, współżycia płciowego oraz drażnienia brodawek sutkowych.',
                    'Wyśpij się dobrze i unikaj alkoholu – nieprzespana noc zaburza poziom kortyzolu i prolaktyny.',
                ],
                'exam_day': [
                    'Zgłoś się rano na czczo (kortyzol zwykle ok. 7:00–8:30; prolaktyna ok. 2–3 godziny po przebudzeniu – sprawdź zalecenie lekarza).',
                    'Przed pobraniem usiądź spokojnie i odpocznij min. 15–20 minut, żeby zminimalizować wyrzut hormonów stresu.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    'Zapisaną datę pierwszego dnia ostatniej miesiączki (jeśli dotyczy) i listę leków.',
                ],
                'milestones': {
                    3: 'Zweryfikuj wymagany dzień cyklu (jeśli dotyczy) i odstaw wysokie dawki biotyny.',
                    1: 'Dobry sen, zero alkoholu i ciężkiego wysiłku; przy prolaktynie bez współżycia 24 h przed.',
                    0: 'Dzień badań hormonalnych! Rano na czczo, odpocznij 15–20 minut przed samym pobraniem.',
                },
                'card_title': 'Hormony i kortyzol',
                'card_desc': 'Dzień cyklu, odpoczynek przed pobraniem',
                'icon_id': 'blood_hormones',
            },
            'Krzepnięcie (INR, PT, APTT) i gospodarka żelazem': {
                'earlier': [
                    'Przy badaniu samego poziomu żelaza (oraz TIBC) skonsultuj z lekarzem odstawienie suplementów żelaza i multiwitamin na 2–3 dni przed pobraniem – inaczej wynik będzie sztucznie zawyżony.',
                    'Przy oznaczaniu INR (leczenie warfaryną / acenokumarolem) przyjmuj leki o stałej porze i nie zmieniaj gwałtownie diety bogatej w witaminę K (np. szpinak, jarmuż, brokuły).',
                ],
                'day_before': [
                    'Unikaj alkoholu i ciężkich posiłków wieczorem.',
                    'Przy badaniu żelaza i ferrytyny unikaj intensywnego wysiłku fizycznego oraz infekcji (stan zapalny fałszywie zawyża ferrytynę).',
                ],
                'exam_day': [
                    'Przyjdź rano (7:00–10:00) na czczo – poziom żelaza ma wyraźny rytm dobowy i waha się po posiłkach.',
                    'Wypij szklankę czystej wody niegazowanej i odpocznij 10–15 minut przed pobraniem.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    'Dzienniczek dawkowania leków przeciwkrzepliwych (przy kontroli INR).',
                ],
                'milestones': {
                    3: 'Przy badaniu żelaza zapytaj lekarza o krótką przerwę w suplementach żelaza przed pobraniem.',
                    1: 'Bez alkoholu i wysiłku; zjedz lekką kolację ok. 10–12 godzin przed pobraniem.',
                    0: 'Dzień pobrania krwi! Rano na czczo, wypij szklankę wody niegazowanej.',
                },
                'card_title': 'Krzepnięcie i żelazo',
                'card_desc': 'INR, APTT, żelazo, ferrytyna',
                'icon_id': 'blood_coag',
            },
            'PSA (antygen gruczołu krokowego)': {
                'earlier': [
                    'Badanie PSA najlepiej wykonać PRZED badaniem urologicznym per rectum (DRE) lub USG przezodbytniczym – po takim badaniu lub cewnikowaniu należy odczekać termin wskazany przez urologa (zwykle kilka dni do 2 tygodni, a po biopsji prostaty ok. 4–6 tygodni).',
                    'W trakcie ostrej infekcji dróg moczowych lub zapalenia prostaty wynik PSA bywa przejściowo podwyższony – omów termin z lekarzem.',
                ],
                'day_before': [
                    'Przez pełne 48 godzin przed pobraniem zachowaj wstrzemięźliwość seksualną (bez ejakulacji).',
                    'Przez 48 godzin unikaj jazdy na rowerze, motocyklu, jazdy konnej oraz intensywnego wysiłku fizycznego uciskającego krocze.',
                ],
                'exam_day': [
                    'Nie musisz być rygorystycznie na czczo (chyba że jednocześnie robisz inne badania krwi), ale lepiej przyjść rano po lekkiej kolacji i wypić szklankę wody.',
                    'Kolejne kontrolne oznaczenia PSA wykonuj w miarę możliwości w tym samym laboratorium.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    'Poprzednie wyniki PSA do oceny dynamiki w czasie.',
                ],
                'milestones': {
                    2: 'Na 48 godzin przed PSA: bez ejakulacji, bez jazdy na rowerze i bez ciężkiego wysiłku.',
                    1: 'Pamiętaj o dalszym unikaniu jazdy na rowerze i wysiłku uciskającego krocze.',
                    0: 'Dzień badania PSA! Zabierz dokumenty i wcześniejsze wyniki do porównania.',
                },
                'card_title': 'PSA (prostata)',
                'card_desc': '48 h bez roweru i ejakulacji',
                'icon_id': 'blood_psa',
            },
        },
    },
    'MARKERY': {
        'name': 'Markery nowotworowe',
        'short': 'Markery nowotworowe',
        'icon': '🧪',
        'accent': '#6366F1',
        'variants': {
            'Ogólne (CEA, CA 125, CA 15-3, CA 19-9, AFP, HE4, SCC, NSE)': {
                'earlier': [
                    'Odstaw suplementy diety z wysokimi dawkami biotyny (witamina B7) na 48–72 godziny przed pobraniem – może ona zafałszować wyniki oznaczeń immunochemicznych.',
                    'Przy badaniu CA 125 (i HE4 / ROMA) u kobiet miesiączkujących unikaj pobrania w trakcie miesiączki – krwawienie miesięczne może fizjologicznie podnosić poziom CA 125.',
                    'Jeśli monitorujesz leczenie, kolejne oznaczenia tego samego markera wykonuj najlepiej w tym samym laboratorium (ta sama metoda analityczna zapewnia porównywalność wyników).',
                ],
                'day_before': [
                    'Przez 24–48 godzin przed pobraniem unikaj alkoholu oraz intensywnego wysiłku fizycznego.',
                    'Zjedz lekką, nietłustą kolację wieczorem (lipemiczna surowica po tłustym posiłku może zakłócać pomiar).',
                ],
                'exam_day': [
                    'Zgłoś się rano na czczo (8–12 godzin bez jedzenia), wypijając szklankę czystej wody niegazowanej.',
                    'Przed badaniem nie pal papierosów (palenie tytoniu wpływa m.in. na wyższe wartości CEA – poinformuj o tym lekarza).',
                    'Pamiętaj: pojedynczy podwyższony wynik markera nie oznacza automatycznie nowotworu (wpływają na niego też stany zapalne) – wynik zawsze interpretuje lekarz.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    'Poprzednie wyniki markerów (z nazwą laboratorium/metody) do porównania.',
                ],
                'milestones': {
                    3: 'Odstaw suplementy z wysoką biotyną na 48–72 h przed badaniem markerów.',
                    1: 'Bez alkoholu i ciężkiego wysiłku fizycznego; zjedz lekką, nietłustą kolację.',
                    0: 'Dzień badania markerów! Rano na czczo, wypij szklankę czystej wody, nie pal przed pobraniem.',
                },
                'card_title': 'Markery ogólne',
                'card_desc': 'CEA, CA 125, CA 15-3, CA 19-9, AFP',
                'icon_id': 'marker_general',
            },
            'PSA (marker prostaty – całkowity / wolny)': {
                'earlier': [
                    'Badanie wykonaj przed badaniem per rectum (DRE) lub po przerwie zaleconej przez urologa (po DRE/TRUS zwykle kilka dni–2 tygodnie, po biopsji prostaty ok. 4–6 tygodni).',
                    'Kolejne oznaczenia kontrolne najlepiej wykonywać w tym samym laboratorium.',
                ],
                'day_before': [
                    'Przez 48 godzin przed pobraniem unikaj współżycia / ejakulacji.',
                    'Przez 48 godzin nie jeździj na rowerze, motocyklu ani konno i unikaj ciężkich treningów.',
                ],
                'exam_day': [
                    'Zgłoś się rano (najlepiej na czczo, jeśli robisz też inne parametry, albo po lekkim posiłku) i wypij szklankę wody.',
                    'Zgłoś lekarzowi ewentualne objawy infekcji dróg moczowych.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    'Wcześniejsze wyniki PSA.',
                ],
                'milestones': {
                    2: 'Start 48-godzinnej przerwy od ejakulacji, jazdy na rowerze i intensywnego treningu.',
                    1: 'Kontynuuj unikanie jazdy na rowerze i wysiłku przed jutrzejszym PSA.',
                    0: 'Dzień badania PSA! Zabierz dowód, skierowanie i poprzednie wyniki.',
                },
                'card_title': 'PSA (prostata)',
                'card_desc': '48 h bez roweru i ejakulacji',
                'icon_id': 'blood_psa',
            },
            'Markery tarczycy (kalcytonina, tyreoglobulina)': {
                'earlier': [
                    'Odstaw suplementy z wysokimi dawkami biotyny (witamina B7) na 48–72 godziny przed pobraniem.',
                    'Przy kontroli tyreoglobuliny (Tg) zazwyczaj oznacza się równocześnie przeciwciała anty-TG; potwierdź z endokrynologiem schemat przyjęcia porannej lewotyroksyny.',
                ],
                'day_before': [
                    'Unikaj alkoholu i intensywnego wysiłku fizycznego przez 24 godziny przed pobraniem.',
                    'Zjedz lekką kolację ok. 10–12 godzin przed porannym pobraniem.',
                ],
                'exam_day': [
                    'Przyjdź wcześnie rano na czczo (szczególnie ważne dla kalcytoniny), wypij szklankę czystej wody.',
                    'Nie pal papierosów przed badaniem i odpocznij 10–15 minut przed pobraniem.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    'Poprzednie wyniki kalcytoniny / tyreoglobuliny oraz listę leków.',
                ],
                'milestones': {
                    3: 'Przerwij suplementy z biotyną (48–72 h przed) i potwierdź u lekarza kwestię porannej lewotyroksyny.',
                    1: 'Bez alkoholu i wysiłku; lekka kolacja ok. 10–12 h przed pobraniem.',
                    0: 'Dzień oznaczenia markerów tarczycy! Rano na czczo, czysta woda, bez palenia.',
                },
                'card_title': 'Markery tarczycy',
                'card_desc': 'Kalcytonina, tyreoglobulina, anty-TG',
                'icon_id': 'blood_thyroid',
            },
        },
    },
    'GENETYCZNE': {
        'name': 'Badania genetyczne',
        'short': 'Badania genetyczne',
        'icon': '🧬',
        'accent': '#0EA5E9',
        'variants': {
            'Z krwi żylnej (BRCA1/2, panele onkologiczne, kariotyp, NGS)': {
                'earlier': [
                    'Bardzo ważne: jeśli w ciągu ostatnich 2–3 miesięcy miałeś(aś) przetoczenie krwi (transfuzję) lub kiedykolwiek przeszczep szpiku/komórek krwiotwórczych – KONIECZNIE zgłoś to przed pobraniem (DNA dawcy może zafałszować wynik i lekarz może zalecić odczekanie lub pobranie innego materiału).',
                    'Zbierz informacje o zachorowaniach w rodzinie (rodzice, rodzeństwo, dziadkowie, ciotki/wujkowie – jaki nowotwór/choroba i w jakim wieku wystąpiła) oraz wcześniejsze wyniki histopatologii.',
                ],
                'day_before': [
                    'Nie musisz być na czczo i nie trzeba stosować specjalnej diety – DNA nie zależy od posiłków.',
                    'Unikaj alkoholu i dobrze się nawadniaj (łatwiejsze pobranie krwi).',
                ],
                'exam_day': [
                    'Zjedz lekkie śniadanie i wypij 1–2 szklanki wody przed wyjściem z domu (chyba że jednocześnie robisz inne badania krwi wymagające bycia na czczo).',
                    'Przyjmij wszystkie stałe leki normalnie.',
                    'Na miejscu wypełnisz i podpiszesz formularz świadomej zgody na badanie genetyczne.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie (lub zlecenie badania).',
                    'Dokumentację medyczną (wypisy, wynik histopatologiczny) oraz notatki o chorobach w rodzinie.',
                    'Okulary do czytania (do podpisania zgody i ankiety rodzinnej).',
                ],
                'milestones': {
                    7: 'Spisz historię chorób/nowotworów w rodzinie (kto, na co i w jakim wieku chorował) i sprawdź, czy nie było niedawnej transfuzji krwi.',
                    1: 'Przygotuj dokumentację medyczną i dowód; pamiętaj, że nie musisz być na czczo.',
                    0: 'Dzień badania genetycznego! Zjedz lekki posiłek, dobrze się nawodnij i zabierz dokumentację.',
                },
                'card_title': 'Z krwi żylnej',
                'card_desc': 'Nie na czczo, zgłoś transfuzję',
                'icon_id': 'gen_blood',
            },
            'Z wymazu z policzka / próbki śliny': {
                'earlier': [
                    'Sprawdź instrukcję zestawu lub pracowni – jeśli miałeś(aś) przeszczep szpiku, poinformuj o tym genetyka przed wyborem rodzaju próbki.',
                    'Zbierz dokumentację medyczną i informacje o zachorowaniach w rodzinie.',
                ],
                'day_before': [
                    'Nie wymaga specjalnej diety ani modyfikacji stałych leków.',
                ],
                'exam_day': [
                    'Na minimum 30–60 minut przed pobraniem wymazu lub śliny: nic nie jedz, nie pij (w tym kawy i herbaty), nie żuj gumy, nie myj zębów, nie używaj płynu do płukania ust i nie pal papierosów.',
                    'Nie nakładaj szminki ani błyszczyka na usta przed pobraniem.',
                    'Jeśli punkt zaleca, przepłucz usta czystą wodą na ok. 20–30 minut przed pobraniem.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie / formularz zamówienia.',
                    'Dokumentację medyczną oraz notatki o chorobach w rodzinie.',
                ],
                'milestones': {
                    3: 'Przygotuj dokumentację medyczną i spis chorób występujących w rodzinie.',
                    1: 'Sprawdź godzinę pobrania i zaplanuj przerwę od jedzenia/picia na 1 godzinę przed wymazem.',
                    0: 'Dzień badania genetycznego (wymaz)! Przez min. 30–60 min przed pobraniem bez jedzenia, picia, gumy, mycia zębów i palenia.',
                },
                'card_title': 'Wymaz / ślina',
                'card_desc': 'Bez jedzenia i picia 30–60 min przed',
                'icon_id': 'gen_swab',
            },
        },
    },
    'EEG': {
        'name': 'EEG (Elektroencefalografia)',
        'short': 'EEG',
        'icon': '🧠',
        'accent': '#3B82F6',
        'variants': {
            'Standardowe (w czuwaniu)': {
                'earlier': [
                    'Przyjmuj swoje stałe leki (w tym leki przeciwpadaczkowe) dokładnie tak jak dotychczas, chyba że lekarz neurolog wyraźnie zalecił inaczej.',
                    'Przygotuj pełną listę przyjmowanych leków oraz wcześniejsze opisy EEG lub TK/MR głowy.',
                ],
                'day_before': [
                    'Umyj głowę zwykłym szamponem (wieczorem lub rano w dniu badania) i dokładnie wysusz włosy.',
                    'NIE nakładaj na włosy żadnych odżywek, masek, lakierów, pianek, żeli, olejków ani wosku – utrudniają one przewodnictwo elektrod.',
                    'Wyśpij się normalnie; przez 12–24 godziny przed badaniem unikaj alkoholu, napojów energetycznych i dużych ilości kofeiny.',
                ],
                'exam_day': [
                    'Zjedz normalny, lekki posiłek przed badaniem – NIE przychodź na czczo (niski poziom cukru we krwi zniekształca zapis EEG!).',
                    'Nie pij kawy, mocnej herbaty, coli ani energetyków przed badaniem.',
                    'Zdejmij kolczyki, spinki i opaski. Po badaniu na włosach zostaną ślady żelu/pasty przewodzącej (zmywają się łatwo zwykłą wodą) – warto zabrać grzebień, gumkę lub czapkę.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    'Listę wszystkich przyjmowanych leków oraz poprzednie wyniki EEG / MR głowy.',
                    'Grzebień, gumkę do włosów lub czapkę na powrót (ślady żelu we włosach).',
                ],
                'milestones': {
                    2: 'Sprawdź listę leków i przygotuj wcześniejsze opisy EEG / MR głowy.',
                    1: 'Umyj głowę samym szamponem bez odżywki i lakieru; bez alkoholu i energetyków; wyśpij się dobrze.',
                    0: 'Dzień badania EEG! Zjedz lekki posiłek (nie na czczo!), zero kawy/energetyków, czyste włosy bez kosmetyków.',
                },
                'card_title': 'Standardowe (czuwanie)',
                'card_desc': 'Po śnie, czyste włosy, lekki posiłek',
                'icon_id': 'eeg_awake',
            },
            'Po deprywacji snu (po nieprzespanej nocy)': {
                'earlier': [
                    'Zorganizuj transport powrotny lub osobę towarzyszącą – po nieprzespanej nocy NIE wolno prowadzić samochodu!',
                    'Upewnij się w pracowni co do dokładnej liczby godzin czuwania (u dorosłych zwykle brak snu przez całą noc przed badaniem; u dzieci schemat ustala neurolog).',
                    'Stałe leki przyjmuj zgodnie z zaleceniem lekarza prowadzącego.',
                ],
                'day_before': [
                    'Umyj dokładnie głowę samym szamponem i nie używaj żadnych odżywek, olejków, pianek ani lakierów do włosów.',
                    'W nocy czuwaj zgodnie z instrukcją pracowni – NIE pij w nocy kawy, mocnej herbaty, coli ani napojów energetycznych (zafałszują zapis i utrudnią zaśnięcie podczas badania!).',
                ],
                'exam_day': [
                    'Zjedz lekki posiłek przed badaniem (nie przychodź na czczo!), bez kofeiny i bez drzemek w drodze do pracowni.',
                    'Załóż wygodne ubranie, żeby łatwiej było zasnąć podczas rejestracji EEG.',
                    'Po badaniu wróć bezpiecznie z osobą towarzyszącą i odeśpij w domu.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie.',
                    'Spis leków i poprzednie opisy badań neurologicznych.',
                    'Grzebień lub czapkę (po badaniu na włosach zostanie zmywalny żel).',
                ],
                'milestones': {
                    3: 'Zaplanuj wolny dzień i transport powrotny – po deprywacji snu nie możesz prowadzić auta.',
                    1: 'Umyj głowę bez odżywki/lakieru; przed Tobą noc czuwania BEZ kawy, energetyków i alkoholu.',
                    0: 'Dzień EEG po deprywacji snu! Zjedz lekki posiłek, nie pij kawy, nie zasypiaj po drodze i nie prowadź auta.',
                },
                'card_title': 'Po deprywacji snu',
                'card_desc': 'Noc bez snu i kawy, zakaz jazdy autem',
                'icon_id': 'eeg_sleep',
            },
        },
    },
    'EMG': {
        'name': 'EMG (Elektromiografia / ENG)',
        'short': 'EMG',
        'icon': '⚡',
        'accent': '#F59E0B',
        'variants': {
            'Przewodnictwo nerwowe (ENG) i/lub EMG igłowe': {
                'earlier': [
                    'Jeśli masz wszczepiony rozrusznik serca, kardiowerter-defibrylator (ICD) lub neurostymulator – zgłoś to pracowni z wyprzedzeniem.',
                    'Jeśli przyjmujesz leki przeciwkrzepliwe (np. warfaryna, acenokumarol, Eliquis, Xarelto, Pradaxa, heparyna), poinformuj o tym lekarza przed badaniem (ważne zwłaszcza przy EMG igłowym – nigdy nie odstawiaj leków na własną rękę!).',
                    'W przypadku badania w kierunku miastenii (próba miasteniczna / SFEMG) skonsultuj z neurologiem, czy w dniu badania należy czasowo wstrzymać poranną dawkę leku (np. Mestinonu).',
                ],
                'day_before': [
                    'Nie musisz być na czczo – zaplanuj normalne posiłki i przyjmij stałe leki (chyba że neurolog zalecił inaczej przy próbie miastenicznej).',
                    'Przygotuj luźne, wygodne ubranie umożliwiające łatwe odsłonięcie badanych kończyn (np. luźne spodnie do podciągnięcia powyżej kolan, bluzka z krótkim rękawem).',
                ],
                'exam_day': [
                    'Umyj dokładnie skórę rąk i nóg, ale w dniu badania NIE smaruj jej żadnym kremem, balsamem, oliwką ani maścią – tłusta warstwa zakłóca przyleganie i przewodnictwo elektrod.',
                    'Zadbaj o ciepłe dłonie i stopy (w chłodne dni załóż ciepłe rękawiczki i skarpety; przyjdź 15 minut wcześniej, żeby ogrzać ręce/nogi w poczekalni) – wychłodzenie skóry sztucznie spowalnia przewodnictwo nerwowe!',
                    'Zjedz normalny posiłek przed badaniem i zdejmij biżuterię/zegarek z badanej kończyny.',
                ],
                'bring': [
                    'Dowód osobisty i skierowanie (z dokładnym wskazaniem badanych nerwów/mięśni).',
                    'Pełną listę przyjmowanych leków (szczególnie przeciwkrzepliwych i neurologicznych).',
                    'Wcześniejsze wyniki EMG, MR kręgosłupa lub konsultacji neurologicznych.',
                ],
                'milestones': {
                    7: 'Sprawdź skierowanie; jeśli masz rozrusznik/ICD, bierzesz leki p/krzepliwe lub masz próbę miasteniczną – potwierdź zalecenia z lekarzem.',
                    1: 'Przygotuj luźne ubranie do odsłonięcia kończyn i pamiętaj: jutro zero kremów i balsamów na skórę!',
                    0: 'Dzień badania EMG! Skóra bez kremu/balsamu, ciepłe ręce i stopy, zjedz normalny posiłek i zabierz listę leków.',
                },
                'card_title': 'ENG / EMG igłowe',
                'card_desc': 'Ciepłe kończyny, skóra bez kremów',
                'icon_id': 'emg_std',
            },
        },
    },
    "POZ": {
        "name": "Wizyta w POZ (Podstawowa Opieka Zdrowotna)",
        "short": "Wizyta w POZ",
        "icon": "🩺",
        "accent": "#0F9085",
        "variants": {
            "Konsultacja lekarska (lekarz rodzinny / internista / pediatra)": {
                "card_title": "Konsultacja lekarska POZ",
                "card_desc": "Lekarz rodzinny, internista lub pediatra (NFZ)",
                "icon_id": "poz_doctor",
                "earlier": [
                    "Upewnij się, że masz złożoną aktywną deklarację POZ w wybranej placówce (np. POLMED lub Radomskie Centrum Rodziny) – możesz to sprawdzić w Internetowym Koncie Pacjenta (IKP).",
                    "Spisz na kartce lub w telefonie listę wszystkich przyjmowanych na stałe leków wraz z dawkami oraz ewentualne uczulenia.",
                    "Jeśli przychodzisz z wynikami badań (krew, USG, RTG, TK, MR) lub wypisem ze szpitala, przygotuj je w jednej teczce.",
                ],
                "day_before": [
                    "Zapisz główne objawy (od kiedy trwają, co je nasila, jaka była temperatura lub ciśnienie) oraz pytania do lekarza, aby o niczym nie zapomnieć.",
                    "Jeśli wizyta dotyczy przedłużenia recept, sprawdź nazwy leków i liczbę potrzebnych opakowań.",
                ],
                "exam_day": [
                    "Zabierz dokument tożsamości ze zdjęciem (lub mObywatel) i przyjdź 10 minut przed godziną wizyty.",
                    "Na wizycie możesz uzyskać m.in. konsultację lekarską, e-receptę, e-skierowanie na badania lub do specjalisty, e-zwolnienie (L4) oraz plan diagnostyki z koszyka POZ.",
                ],
                "bring": [
                    "Dowód osobisty / mObywatel (dla dziecka: numer PESEL i książeczka zdrowia dziecka).",
                    "Lista aktualnie przyjmowanych leków i dawek.",
                    "Dotychczasowe wyniki badań, karty informacyjne ze szpitala oraz dzienniczek pomiarów ciśnienia lub glikemii (jeśli prowadzisz).",
                ],
                "milestones": {
                    3: "Sprawdź w IKP, czy masz aktywną deklarację POZ i przygotuj listę przyjmowanych leków.",
                    1: "Spakuj wyniki badań, wypisy ze szpitala i spisz pytania do lekarza rodzinnego.",
                    0: "Dziś wizyta w POZ! Zabierz dowód osobisty / mObywatel, listę leków i wyniki badań.",
                },
            },
            "Złożenie deklaracji POZ / pierwsza wizyta": {
                "card_title": "Deklaracja POZ (NFZ)",
                "card_desc": "Zapis do lekarza, pielęgniarki i położnej POZ",
                "icon_id": "poz_decl",
                "earlier": [
                    "Wybierz placówkę POZ (np. Centrum Medyczne POLMED z usługami POZ lub Radomskie Centrum Rodziny w Radomiu).",
                    "Deklarację wyboru lekarza, pielęgniarki i położnej POZ możesz złożyć bezpłatnie w rejestracji placówki lub online przez Internetowe Konto Pacjenta (IKP / pacjent.gov.pl).",
                    "W ramach NFZ przysługuje bezpłatna zmiana lekarza, pielęgniarki i położnej POZ do 2 razy w roku kalendarzowym (a w razie przeprowadzki również częściej).",
                ],
                "day_before": [
                    "Przygotuj numer PESEL (swój lub dziecka) oraz aktualny adres zamieszkania i numer telefonu do kontaktu.",
                    "Zbierz najważniejszą dokumentację medyczną z poprzedniej przychodni (choroby przewlekłe, lista leków, przebyte operacje).",
                ],
                "exam_day": [
                    "Zgłoś się do rejestracji 15 minut wcześniej, aby wypełnić i podpisać deklarację POZ (jeśli nie była złożona przez IKP).",
                    "Po złożeniu deklaracji możesz korzystać z bezpłatnych świadczeń POZ w ramach NFZ: wizyt lekarskich, badań z koszyka POZ, szczepień, opieki pielęgniarskiej i położniczej.",
                ],
                "bring": [
                    "Dowód osobisty / mObywatel oraz numer PESEL.",
                    "Dla dziecka: książeczka zdrowia dziecka i karta szczepień (jeśli posiadasz).",
                    "Lista leków stałych i najważniejsze wypisy / wyniki badań.",
                ],
                "milestones": {
                    3: "Możesz złożyć deklarację POZ online przez IKP lub przygotować dane do złożenia w rejestracji.",
                    1: "Przygotuj dokument tożsamości, listę leków i najważniejszą dokumentację medyczną.",
                    0: "Dziś pierwsza wizyta / zapis do POZ! Przyjdź 15 minut wcześniej z dowodem osobistym.",
                },
            },
            "Pielęgniarka / położna POZ (szczepienia, zabiegi, bilans)": {
                "card_title": "Pielęgniarka / położna POZ",
                "card_desc": "Szczepienia, iniekcje, opatrunki, patronaż, bilans",
                "icon_id": "poz_nurse",
                "earlier": [
                    "Jeśli zgłaszasz się na zastrzyk, zdjęcie szwów lub zmianę opatrunku – upewnij się, że masz zlecenie lekarskie oraz ewentualny przepisany preparat.",
                    "Przed szczepieniem ochronnym sprawdź, czy wymagana jest wcześniejsza kwalifikacja lekarska w tym samym dniu.",
                    "W przypadku opieki położnej POZ (ciąża, połóg, wizyta patronażowa noworodka) potwierdź termin i miejsce wizyty (gabinet lub dom).",
                ],
                "day_before": [
                    "Zaobserwuj, czy nie masz gorączki lub objawów ostrej infekcji (szczególnie przed planowanym szczepieniem).",
                    "Przygotuj książeczkę szczepień / książeczkę zdrowia dziecka lub kartę ciąży.",
                ],
                "exam_day": [
                    "Załóż wygodne ubranie z łatwym dostępem do ramienia (szczepienie, pomiar ciśnienia) lub miejsca zabiegu.",
                    "Po szczepieniu zaplanuj ok. 15–30 minut spokojnego odpoczynku w poczekalni zgodnie z zaleceniem personelu.",
                ],
                "bring": [
                    "Dowód osobisty / mObywatel.",
                    "Zlecenie lekarskie (na iniekcje, opatrunki lub zabiegi) oraz lek/szczepionkę, jeśli została zakupiona w aptece.",
                    "Książeczka zdrowia dziecka / karta szczepień lub karta ciąży (gdy dotyczy).",
                ],
                "milestones": {
                    1: "Sprawdź, czy masz zlecenie lekarskie, książeczkę szczepień i brak objawów infekcji.",
                    0: "Dziś wizyta w gabinecie pielęgniarki / położnej POZ! Zabierz dokument tożsamości i zlecenie.",
                },
            },
        },
    },
}
