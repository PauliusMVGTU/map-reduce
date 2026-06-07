import sys

#sukuriame kintamuosius 
dabartinisMarsrutas = None #key
dabartinisSiuntuSkaicius = 0 #value
dabartinisSvoris = 0.0 #value

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    #isdaliname key ir values (marsrutas, siuntuskaicius+svoris)
    marsrutas, val = line.split('\t', 1)
    #isdaliname values (siuntuskaicius, svoris)
    siuntuSkaicius, svoris = val.split(',')
    try:
        #konvertuojame stringus i intus arba floatus
        siuntuSkaicius = int(siuntuSkaicius)
        svoris = float(svoris)
    except ValueError:
        continue
    
    if dabartinisMarsrutas == marsrutas:
        dabartinisSiuntuSkaicius = siuntuSkaicius + dabartinisSiuntuSkaicius
        dabartinisSvoris = svoris + dabartinisSvoris
    else:
        if dabartinisMarsrutas is not None:
            #rasome lentele
            print('%s\t%s\t%s' % (dabartinisMarsrutas, dabartinisSiuntuSkaicius, round(dabartinisSvoris, 2)))

        dabartinisMarsrutas = marsrutas
        dabartinisSiuntuSkaicius = siuntuSkaicius
        dabartinisSvoris = svoris
#parasome paskutine lenteles eilute
if dabartinisMarsrutas == marsrutas:
    print('%s\t%s\t%s' % (dabartinisMarsrutas, dabartinisSiuntuSkaicius, round(dabartinisSvoris, 2)))