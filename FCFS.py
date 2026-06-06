from GeneratorProcesow import generatorDanych
import numpy as np
#dane
arrivalTime = "1 10" #przedzial czasu przybycia
completionTime = 11.5 #srednia czasu wykonywania
odchylenie = 1 #jak przeskalowane chcemy miec odchylenie standardowe Gaussa
numberOfProcesses = 100 #liczba procesów
numberOfSequences = 100 #liczba sekwencji procesów
powtorzenie = False
Dane = generatorDanych(arrivalTime,completionTime,odchylenie,numberOfProcesses,numberOfSequences,powtorzenie)#(id(arrival,completion))
timeEnded = np.zeros([numberOfSequences,numberOfProcesses],dtype=int)
timeStarted = np.zeros([numberOfSequences,numberOfProcesses],dtype=int)
timeWaited = np.zeros([numberOfSequences,numberOfProcesses],dtype=int)
avgEnded=0;avgWaited=0
#print(Dane)
for i in range(numberOfSequences):
    time = 0
    completedProcesses = 0
    timeOnCurrentProcess=0
    queue = []
    #main loop processu 
    while completedProcesses != numberOfProcesses:
        #Dodanie wszytskich procesów do kolejki które mają czas dotarcia równy aktualnemu czasowi
        #print("time", time, "queue", queue)
        for j in range(numberOfProcesses):
            if(Dane[i][j][1][0] == time):
                queue.append(Dane[i][j])
                #print("Dane[i][j]", Dane[i][j])
        
        
        if bool(queue):
            #print("queue[0]",queue[0])
            #print("timeOn curr procs",timeOnCurrentProcess)
            #sprawdzenie czy aktualny proces się już skończył, jeśli tak, to usunięcie go z kolejki
            if(queue[0][1][1] == timeOnCurrentProcess):
                timeOnCurrentProcess = 0
                #print(queue[0],"removed from queue")
                #zapisanie czasu kiedy dany proces sie skoczyl
                timeEnded[i][queue[0][0]] = time
                queue.pop(0)
                completedProcesses += 1
            timeOnCurrentProcess+=1
        time+=1
    #for a in Dane[i]:
        #print(a[1][0],a[1][1])
    #print("timeEnded",timeEnded[i],"trwanie calego cyklu", max(timeEnded[i]))
    avgEnded+=max(timeEnded[i])
    #policzenie kiedy proces sie zaczal i ile czekal na rozpoczecie po pojawieniu sie
    for b in range(len(timeEnded[i])):
        #print(timeEnded[i][b],Dane[i][b][1][0])
        timeStarted[i][b]=(int(timeEnded[i][b])-int(Dane[i][b][1][1]))
        timeWaited[i][b] = timeStarted[i][b] - int(Dane[i][b][1][0])
    #print("timeStarted",timeStarted[i])
    #print("timeWaited",timeWaited[i],"avg", np.mean(timeWaited[i]))
    avgWaited+=np.mean(timeWaited[i])
print("sredni czas oczekiwania", avgWaited/numberOfSequences)
print("sredni czas trwania cykly", avgEnded/numberOfSequences)
#print(help(generatorDanych))
