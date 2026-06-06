#jesli czas wykonywania jest taki sam nie zawsze bierze ten ktory pojawil sie pierwszy czy to problem ?

from GeneratorProcesow import generatorDanych
import numpy as np
#dane
arrivalTime = "1 10" #przedzial czasu przybycia
completionTime = 11.5 #srednia czasu wykonywania
odchylenie = 1 #jak przeskalowane chcemy miec odchylenie standardowe Gaussa
numberOfProcesses = 100 #liczba procesów
numberOfSequences = 100 #liczba sekwencji procesów
powtorzenie = True
Dane = generatorDanych(arrivalTime,completionTime,odchylenie,numberOfProcesses,numberOfSequences,powtorzenie)#(id(arrival,completion))
timeEnded = np.zeros([numberOfSequences,numberOfProcesses],dtype=int)
timeStarted = np.zeros([numberOfSequences,numberOfProcesses],dtype=int)
timeWaited = np.zeros([numberOfSequences,numberOfProcesses],dtype=int)
avgEnded=0;avgWaited=0
#print(Dane)
def sortHelp(x):
    return x[1][1]
for i in range(numberOfSequences):
    time =0
    tab =[]
    completedProcesses = 0
    x=((1,(1,1)))
    #Main loop dla kazdej sekwencji
    while completedProcesses != numberOfProcesses:
        #print("time", time, "tab",tab)
        for j in Dane[i]:
            #print("time-x[1][1]", time-x[1][1], "<= j[1][0]",j[1][0],"<= time", time)
            if ((time-x[1][1]+1)<= j[1][0] <= time):
                tab.append(j)
                #print("appended", j)
        tab.sort(key=sortHelp)
        if bool(tab):
            #print("selected element",tab[0])
            timeStarted[i][tab[0][0]] = time
            time+=tab[0][1][1]
            x=tab.pop(0)
            completedProcesses+=1
        else:
            time+= 1
            x=((1,(1,1)))
        
  
    for a in range(len(timeStarted[i])):
        timeEnded[i][a] = int(timeStarted[i][a]) + int(Dane[i][a][1][1])
        timeWaited[i][a] = int(timeStarted[i][a])- int(Dane[i][a][1][0])
    #print("timeEnded",timeEnded[i],"trwanie calego cyklu", max(timeEnded[i]))
    avgEnded+=max(timeEnded[i])
    #print("timeStarted",timeStarted[i])
    #print("timeWaited",timeWaited[i],"avg", np.mean(timeWaited[i]))
    avgWaited+=np.mean(timeWaited[i])
print("sredni czas oczekiwania", avgWaited/numberOfSequences)
print("sredni czas trwania cykly", avgEnded/numberOfSequences)