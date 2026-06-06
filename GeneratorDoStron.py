import numpy as np
def generatorDoStron(numberOfRequests,numberOfSequences, przedzialStron,odchylenie,srednia,powtorzenie):
    '''
    numberOfRequests - ilość requestów które chcemy wygenerować(int)
    numberOfSequences - ilość sekwencji requestów które chcemy wygenerować(int)
    przedzialStron - przedział stron po spacji które chcemy żeby były generowane(ignorowane jeśli damy coś w odchleniu)(string)
    odchylenie - 0 jeśli chcemy równy rozkład stron w przedziale podanym, jeśli nie, to jak chcemy miec przeskalowaną krzywą Gaussa(float)
    srednia - srednia generowanych stron(jesli chcemy rozklad gaussa)(float)
    powtorzenie - czy zwrocic ta sekwencje co ostatnio (bool)
    '''
    wygenerowaneSekwencje = []#tablica 2d
    if powtorzenie:
        with open("GDSlast.txt","r") as f:
            wygenerowaneSekwencje = eval(f.read())
        return wygenerowaneSekwencje
    else:
        #main loop
        for i in range(numberOfSequences):
            wygenerowaneRequesty = []
            for j in range(numberOfRequests):
                #generowanie randomowej liczby w przedziale
                if(odchylenie == 0):
                    x = przedzialStron.split()
                    wygenerowaneRequesty.append(np.random.randint(int(x[0]),int(x[1])+1))
                #generowanie liczby z przeskalowaniem gaussa, niestety nie jest idealnie przez to że jestem zmuszony użyć round
                else:
                    wygenerowaneRequesty.append(round(np.random.normal(loc=srednia,scale=odchylenie)))
            wygenerowaneSekwencje.append(wygenerowaneRequesty)
            with open("GDSlast.txt","w") as f:
                f.write(str(wygenerowaneSekwencje))
                
        return wygenerowaneSekwencje
