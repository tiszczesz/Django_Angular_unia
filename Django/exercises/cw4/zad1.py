from pathlib import Path
def cw1_txt_search(kat):
        katalog = Path(kat)
        print(katalog)
        pliki_txt = [sciezka for sciezka in katalog.glob("*.txt") if sciezka.is_file()]
        return pliki_txt

def LinesFromFile(filename):
       
        sciezka = Path(filename)
        if not sciezka.exists():
            return []        
        wiersze = [wiersz.strip() for wiersz in sciezka.read_text(encoding="utf-8").splitlines() if wiersz.strip()]
        return wiersze

def MyStat(data):
       charsCount = 0
       vowels = "aeiouy"
       alpha = 0
       vowelsCount = 0
       for line in data:
            for c in line:
                  if c.lower() in vowels:
                     vowelsCount += 1   
                  if c.isalpha():
                    alpha += 1          
            charsCount = len(line)+charsCount
       return {
                "chars":charsCount,
                "alpha":alpha,
                "vowels":vowelsCount
                }

#print(cw1_txt_search("dd"))
data = LinesFromFile("test.txt")
print(MyStat(data))
#print(LinesFromFile("data.txt"))