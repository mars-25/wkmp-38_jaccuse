"""OSKARŻAM!, autor: Al Sweigart.
Gra dektektywistyczna o zagubionym kocie."""

import time, random, sys 

# Deklaracja stałych:
SUSPECTS = ['HRABIA HAUTDOG', 'MAXIMUM POWERS', 'BILL MONOPOLIS', 'SENATOR SCHMEAR', 
            'PANI FEATHERTOSS', 'DR JEAN SPLICER', 'KLAUN RAFFLES', 'ESPRESSA TOFFEEPOT', 
            'CECIL EDGAR VANDERRON']
ITEMS = ['LATARKA', 'ŚWIECZNIK', 'TĘCZOWA FLAGA', 'KARUZELA CHOMIKA', 'KASETA VHS Z ANIME', 
         'SŁOIK OGÓRKÓW', 'JEDEN KOWBOJSKI BUT', 'CZYSTE MAJTKI', 'KARTA PODARUNKOWA']
PLACES = ['ZOO', 'STARA STODOŁA', 'JEZIORO Z KACZKAMI', 'RATUSZ', 'POPULARNA KAWIARNIA', 
          'DYSKOTEKA', 'MUZEUM GIER VIDEO', 'BIBLIOTEKA UNIWERSYTECKA', 
          'AKWEN Z ALIGATOREM ALBINOSEM']
TIME_TO_SOLVE = 300     # 300 sekund (5 minut) na rozwiązanie zagadki.

# Pierwsze litery i najdłuższa nazwa miejsca są potrzebne do wyświetlenia menu:
PLACE_FIRST_LETTERS = {}
LONGEST_PLACE_NAME_LENGHT = 0 
for place in PLACES:
    PLACE_FIRST_LETTERS[place[0]] = place
    if len(place) > LONGEST_PLACE_NAME_LENGHT:
        LONGEST_PLACE_NAME_LENGHT = len(place)

# Podstawowe sprawdzenie, czy jest tyle samo miejsc, podejrzanych i przedmiotów:
assert len(SUSPECTS) == 9
assert len(ITEMS) == 9
assert len(PLACES) == 9 
# Pierwsze litery muszą być unikatowe:
assert len(PLACE_FIRST_LETTERS.keys()) == len(PLACES)


knownSuspectsAndItems = []
# Słownik odwiedzonych miejsc (cisitedPlaces), gdzie kluczami są miejsca, a wartościami 
# podejrzani i przedmioty które tam się znajdują.
visitedPlaces = {}
currentLocation = 'TAXI'    # Rozpocznij grę na postoju taksówek.
accusedSuspects = []    # Oskarżeni podejrzani nie będą dawać wksazówek.
liars = random.sample(SUSPECTS, random.randint(3, 4))
accusationsLeft = 3 # Możesz oskarżyć maksymalnie 3 osoby.
culprit = random.choice(SUSPECTS)

# Te same indeksy łączą podejrzanego, przedmiot i miejsce.
random.shuffle(SUSPECTS)
random.shuffle(ITEMS)
random.shuffle(PLACES)

# Utwórz strukturę danych dla wskazówek o przedmiocie i podejrzanym, podanych przez 
# osoby prawdomówne.
# Słownik ze wskazówkami (clues), gdzie klucze to podejrzani proszeni o wskazówkę,
# a wartości - słownik z daną wskazówką.
clues = {}
for i, interviewee in enumerate(SUSPECTS):
    if interviewee in liars:
        continue    # Na tym etapie pomiń kłamców.

    # Kluczami słownika wskazówek są przedmioty i podejrzani, 
    # a wartością jest podana wskazówka.
    clues[interviewee] = {} 
    clues[interviewee]['debug_liar'] = False    # Przydatne podczas rozwiązywania problemów.

    for item in ITEMS:  # Wybierz wskazówkę o każdym przedmiocie.
        if random.randint(0, 1) == 0:   # Powiedz, gdzie jest dany przedmiot:
            clues[interviewee][item] = PLACES[ITEMS.index(item)]
        else:   # Powiedz, kto ma dany przedmiot:
            clues[interviewee][item] = SUSPECTS[ITEMS.index(item)]
    for suspect in SUSPECTS:    # Wybierz wskazówkę o każdym podejrzanym.
        if random.randint(0, 1) == 0:   # Powiedz gdzie jest podejrzany:
            clues[interviewee][suspect] = PLACES[SUSPECTS.index(suspect)]
        else:   # Powiedz, jaki przedmiot ma dany podejrzany:
            clues[interviewee][suspect] = ITEMS[SUSPECTS.index(suspect)]

# Utwórz strukturę danych dla wskazówek podanych przez kłamców 
# na temat każdego przedmiotu i podejrzanego:
for i, interviewee in enumerate(SUSPECTS):
    if interviewee not in liars:
        continue    # Już mamy obsługę osób prawdomównych.

    # Kluczami słownika wskazówek są przdmioty i podejrzani, 
    # a wartością jest podana wskazówka.
    clues[interviewee] = {}
    clues[interviewee]['debug_liar'] = True     # Przydatne podczas rozwiązywania problemów