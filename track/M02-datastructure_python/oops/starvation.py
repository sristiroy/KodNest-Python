import threading
import time

recource = threading.Lock()
high_priority = threading.Event()

def high_priority_task():
    for i in range(5):
        with recource:
            print("High priority thread: ", i)
            high_priority.set()
            time.sleep(2)
def low_priority_task():
    high_priority.wait()
    for i in range(3):
        with recource:
            print("Low priority thread: ", i)
            time.sleep(1)
high_p = threading.Thread(target=high_priority_task)
low_p = threading.Thread(target=low_priority_task)

high_p.start()
low_p.start()

high_p.join()
low_p.join()