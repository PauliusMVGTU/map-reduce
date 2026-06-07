import sys
import re

#nurasinejam eilutes
for line in sys.stdin:
    #isskaidom eilutes
    line = line.strip()
    #naudojant regex segmentuojame 
    matches = re.findall(r'{([^{}]+)}', line)
    """
    # Jei norite pamatyti kiekvieną ištrauktą elementą atskirai:
    for item in matches:
        if item: # Praleidžiame tuščius rezultatus, jei tokių būtų
            print(item)
    """
    #sukuriame kintamuosius 
    marsrutas = 0 #key
    siuntuSkaicius = 0 #value
    svoris = 0 #value

    #is regexo issegmentuoto teksto istraukiame reikalingus kintamuosius
    for item in matches:
        if 'marsrutas=' in item:
            #marsrutas=# daliname per puse i sarasa per lygybes zenkla, (marsrutas, x), issaugojame tik marsruto skaiciu
            marsrutas = item.split('=')[1]
        if 'siuntu skaicius=' in item:
            siuntuSkaicius = item.split('=')[1]
        if 'svoris=' in item:
            svoris = item.split('=')[1]
    #jeigu duomenyse nebutu paminetas marsruto numeris, neiskaiciuojame jo
    if marsrutas != 0:
        print(f"{marsrutas}\t{siuntuSkaicius},{svoris}")