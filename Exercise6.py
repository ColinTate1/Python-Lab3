import multiprocessing
from multiprocessing import Process
import random
import time

random.seed()


def inc():
    print(multiprocessing.current_process().name)
    total = 0
    while total < 1000:
        time.sleep(0.5)
        total += random.randrange(1, 100)
        print('inc: {}'.format(total))


def dec():
    print(multiprocessing.current_process().name)
    total = 1000
    while total > 0:
        time.sleep(0.5)
        total -= random.randrange(1, 100)
        print('dec: {}'.format(total))


if __name__ == '__main__':
    process_1 = Process(name='Increment', target=inc)
    process_2 = Process(name='Decrement', target=dec)

    process_1.start()
    process_2.start()

    process_1.join()
    process_2.join()

    print('End program')
