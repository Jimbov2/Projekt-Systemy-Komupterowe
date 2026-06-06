import numpy as np
from GeneratorDoStron import generatorDoStron
#dane
numberOfRequests=100
numberOfSequences=100
przedzialStron="1 20"
odchylenie=0
srednia=0
liczbaRamekDostępnychDlaProcesów = 5
powtorzenie = False
Dane = generatorDoStron(numberOfRequests,numberOfSequences,przedzialStron,odchylenie,srednia,powtorzenie)
#print(Dane)
braukjaceStrony = []
for i in range(numberOfSequences):
    pamiec = []
    brakStron=0
    frequency = np.zeros([int(przedzialStron.split()[1])+1],dtype=int)
    for j in Dane[i]:
        #print("pamiec", pamiec)
        if j not in pamiec:
            brakStron+=1
            #print("brak strony", j)
            if len(pamiec)<liczbaRamekDostępnychDlaProcesów:
                pamiec.append(j)
                frequency[j]+=1
            else:
                a=numberOfRequests
                x=0
                for d in pamiec:
                    #print("frequency[",d,"]", frequency[d])
                    if frequency[d]<a:
                        a=frequency[d]
                        #print("new x", d)
                        x=d
                pamiec.pop(pamiec.index(x))
                #print("usuwam strone", x)
                pamiec.append(j)
                frequency[j]+=1
        else:
            #print("strona",j,"jest w pamieci")
            frequency[j]+=1
    braukjaceStrony.append(brakStron)
print(braukjaceStrony)
print("średnia liczba brakujących stron", np.mean(braukjaceStrony))
