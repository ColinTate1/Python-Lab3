from multiprocessing import Queue, Process
import time

QUEUE_SIZE = 10


def queueConsumer(mq):
    size = 0
    while size < QUEUE_SIZE:
        try:
            size += 1
            print('got: {}'.format(mq.get(timeout=3)))
        except:
            print('Timeout')
            break


if __name__ == "__main__":
    print('start')
    q = Queue(maxsize=QUEUE_SIZE)
    process = Process(target=queueConsumer, args=(q,))

    process.start()

    for m in range(1, QUEUE_SIZE):
        q.put(m)
        print(f'put {m}')
        time.sleep(0.5)

    process.join()

    print('complete')


