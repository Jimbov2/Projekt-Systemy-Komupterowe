import numpy as np
#help(generatorDanch) do wytłumacznia działania
def generatorDanych(arrivalTime, completionTime, odchylenie, NumberOfProcesses, numberOfSequences,powtorzenie):
    '''
    arrivalTime - przedzial czasu przybycia wyrazony w dwóch liczbach po spacji(string)
    completionTime - srednia czasu wykonywania która chcemy(float)
    odchylenie - jak przeskalowane chcemy miec odchylenie standardowe Gaussa(float)
    numberOfProcesses - liczba procesów (int)
    NumberOfSequences - liczba sekwencji procesów (int)
    powtorzenie - czy zwrocic ta sekwencje co ostatnio (bool)
    '''
    if powtorzenie:
        with open("GPlast.txt","r") as f:
            wygenerowaneCiagi = eval(f.read())
        return wygenerowaneCiagi
    wygenerowaneCiagi = []#lista list par(id(arrival,completion))
    arrivalSplit = arrivalTime.split()
    # "main loop" generujące ciągi 
    for i in range(numberOfSequences):
        wygenerowaneProcesy = []#pary(id(arrival,completion))
        for j in range(NumberOfProcesses):
            #generowanie czasów przybycia -> randomowa liczba w zakresie podanym
            generatedArrival = np.random.randint(int(arrivalSplit[0]), int(arrivalSplit[1])+1)
            #generowanie czasow ukonczenia -> dystrybucja gausa przeskalowana przez podane dane z srednia podana przez wejscie funkcji
            #wynik nie jest idealny, ponieważ musze użyć rounda
            generatedCompletion = round(np.random.normal(loc=completionTime,scale=odchylenie))
            wygenerowaneProcesy.append((j,(generatedArrival,generatedCompletion)))
        wygenerowaneCiagi.append(wygenerowaneProcesy)
    with open("GPlast.txt","w") as f:
                f.write(str(wygenerowaneCiagi))
    return wygenerowaneCiagi

