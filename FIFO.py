import numpy as np
from GeneratorDoStron import generatorDoStron
#dane
numberOfRequests=100
numberOfSequences=100
przedzialStron="1 20"
odchylenie=0
srednia=0
liczbaRamekDostępnychDlaProcesów = 5
powtorzenie = True
Dane = generatorDoStron(numberOfRequests,numberOfSequences,przedzialStron,odchylenie,srednia,powtorzenie)
#print(Dane)
braukjaceStrony = []
for i in range(numberOfSequences):
    pamiec = []
    brakStron=0
    for j in Dane[i]:
        #print("pamiec", pamiec)
        if j not in pamiec:
            brakStron+=1
            #print("brak strony", j)
            if len(pamiec)<liczbaRamekDostępnychDlaProcesów:
                pamiec.append(j)
            else:
                x=pamiec.pop(0)
                #print("usuwam strone", x)
                pamiec.append(j)
        #else:
            #print("strona",j,"jest w pamieci")
    braukjaceStrony.append(brakStron)
print(braukjaceStrony)
print("średnia liczba brakujących stron", np.mean(braukjaceStrony))