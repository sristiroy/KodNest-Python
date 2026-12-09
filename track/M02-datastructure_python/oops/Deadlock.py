import threading
import time
baramastra = threading.Lock()
pashupatastra = threading.Lock()

def Rama():
    baramastra.accure()
    print("Baramastra is accuired by Rama")
    time.sleep(5)
    pashupatastra.accure()
    print("Pashupatastra is accuired by Rama")
    time.sleep(5)
    pashupatastra.release()
    baramastra.release()
def Ravana():
    pashupatastra.accure()
    print("Pashupatastra is accuired by Rama")
    time.sleep(5)
    baramastra.accure()
    print("Baramastra is accuired by Rama")
    time.sleep(5)

t1 = threading.Thread(target = Rama)
t2 = threading.Thread(target = Ravana)

t1.start()
t2.start()

t1.join()
t2.join()

print("Both are deadlocked")
print("Deadlock Prevention")

import threading
baramastra = threading.Lock()
pashupatastra = threading.Lock()

def Rama():
    with baramastra:
        print("Baramastra is acquired by Rama")

        with pashupatastra:
            print("Pashupatastra is acquired by Rama")

def Ravan():
    with pashupatastra:
        print ("Pashupatastrais accuired by Ravan")
        with baramastra:
            print("Baramastra is acquired by Rama")
t1 = threading.Thread(target=Rama)
t1 = threading.Thread(target=Ravana)
t1.start()
t2.start()

t1.join()
t2.join()