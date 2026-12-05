# Funkcje i operacje na napisach oraz znakach w Pythonie

- **Napisy (`str`)** służą do przechowywania tekstu. Są niemutowalne — metody takie jak `replace()` zwracają nowy napis, nie zmieniają istniejącego.

  ```python
  tekst = "Python"
  nowy_tekst = tekst.replace("P", "J")

  print(tekst)      # Python
  print(nowy_tekst) # Jython
  ```

- **Długość napisu — `len()`** zwraca liczbę znaków.

  ```python
  napis = "Ala ma kota"
  print(len(napis))  # 11
  ```

- **Indeksowanie i wycinanie fragmentów** pozwala odczytać znak lub część napisu. Indeksy zaczynają się od `0`, a indeksy ujemne liczą od końca.

  ```python
  napis = "Python"

  print(napis[0])    # P
  print(napis[-1])   # n
  print(napis[1:4])  # yth
  print(napis[:2])   # Py
  print(napis[2:])   # thon
  ```

- **Zmiana wielkości liter**:
  - `upper()` zamienia litery na wielkie.
  - `lower()` zamienia litery na małe.
  - `capitalize()` zamienia pierwszą literę napisu na wielką.
  - `title()` zamienia pierwszą literę każdego wyrazu na wielką.
  - `casefold()` przygotowuje napis do porównań bez uwzględniania wielkości liter.

  ```python
  napis = "python jest przydatny"

  print(napis.upper())      # PYTHON JEST PRZYDATNY
  print(napis.capitalize()) # Python jest przydatny
  print(napis.title())      # Python Jest Przydatny
  print("PYTHON".casefold() == "python".casefold())  # True
  ```

- **Usuwanie białych znaków**:
  - `strip()` usuwa je z początku i końca napisu.
  - `lstrip()` usuwa je z lewej strony.
  - `rstrip()` usuwa je z prawej strony.

  ```python
  napis = "  Python \n"
  print(napis.strip())  # Python
  ```

- **Wyszukiwanie tekstu**:
  - `find(fragment)` zwraca indeks pierwszego wystąpienia albo `-1`, jeśli go nie ma.
  - `count(fragment)` zwraca liczbę wystąpień.
  - `startswith(fragment)` i `endswith(fragment)` sprawdzają początek i koniec napisu.

  ```python
  napis = "Ala ma kota"

  print(napis.find("ma"))       # 4
  print(napis.count("a"))       # 3
  print(napis.startswith("Ala"))  # True
  print(napis.endswith("kota"))   # True
  ```

- **Zamiana fragmentów — `replace()`** tworzy nowy napis, w którym wskazany fragment został zastąpiony.

  ```python
  napis = "Lubię kawę"
  print(napis.replace("kawę", "herbatę"))  # Lubię herbatę
  ```

- **Dzielenie i łączenie napisów**:
  - `split(separator)` dzieli napis na listę.
  - `join(iterowalny_obiekt)` łączy elementy napisem wywołującym metodę.

  ```python
  zdanie = "Ala ma kota"
  slowa = zdanie.split()
  print(slowa)  # ['Ala', 'ma', 'kota']

  wynik = " | ".join(slowa)
  print(wynik)  # Ala | ma | kota
  ```

- **Sprawdzanie rodzaju znaków**:
  - `isalpha()` sprawdza, czy wszystkie znaki są literami.
  - `isdigit()` sprawdza, czy wszystkie znaki są cyframi.
  - `isalnum()` sprawdza, czy wszystkie znaki są literami lub cyframi.
  - `isspace()` sprawdza, czy napis zawiera wyłącznie białe znaki.
  - `islower()` i `isupper()` sprawdzają wielkość liter.

  Pusty napis nie spełnia tych warunków.

  ```python
  print("Python".isalpha())  # True
  print("2025".isdigit())    # True
  print("Python3".isalnum()) # True
  print("   ".isspace())     # True
  ```

- **Operacje na pojedynczym znaku**:
  - `ord(znak)` zwraca numer Unicode znaku.
  - `chr(kod)` zwraca znak odpowiadający podanemu numerowi Unicode.

  ```python
  print(ord("A"))  # 65
  print(chr(65))   # A
  ```

- **Sprawdzanie, czy fragment znajduje się w napisie** można wykonać operatorem `in`.

  ```python
  napis = "Python jest czytelny"

  print("Python" in napis)  # True
  print("Java" in napis)    # False
  ```

- **Formatowanie napisów** można wykonać za pomocą f-stringów. Wartości zmiennych umieszcza się w nawiasach klamrowych.

  ```python
  imie = "Ala"
  wiek = 12

  print(f"{imie} ma {wiek} lat.")
  ```

- **Znaki specjalne** zapisuje się za pomocą ukośnika odwrotnego, np. `\n` oznacza nowy wiersz, a `\t` tabulator.

  ```python
  print("Pierwszy wiersz\nDrugi wiersz")
  print("Imię:\tAla")
  ```

- **Pętla po znakach** pozwala przetworzyć każdy znak osobno.

  ```python
  for znak in "Python":
      print(znak)
  ```

- **Wskazówki**:
  - Metody napisów nie zmieniają oryginalnego napisu — przypisz wynik do zmiennej, jeśli chcesz go zachować.
  - Do porównań tekstu bez uwzględniania wielkości liter używaj `casefold()`.
  - Do składania wielu fragmentów tekstu używaj `join()`, zamiast wielokrotnie dodawać je operatorem `+`.
