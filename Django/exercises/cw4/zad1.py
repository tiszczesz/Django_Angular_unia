from pathlib import Path
def cw1_txt_search(kat):
        katalog = Path(kat)
        print(katalog)
        pliki_txt = [sciezka for sciezka in katalog.glob("*.txt") if sciezka.is_file()]
        return pliki_txt


print(cw1_txt_search("dd"))