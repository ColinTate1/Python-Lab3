import threading
import time


class StringDeleter(threading.Thread):
    def __init__(self, thread_id, data):
        threading.Thread.__init__(self)
        self.thread_id = thread_id
        self.data = data

    def run(self):
        print(f'Running: {self.thread_id}')
        while len(self.data) > 0:
            print('{}: {}'.format(self.thread_id, self.data))
            self.data = self.data[:-1]
            time.sleep(1.0)


thread_id = 1
data = ['Hi', 'Python', 'Concurrently']
threads = []

for s in data:
    t = StringDeleter(thread_id, s)
    t.start()
    threads.append(t)
    thread_id += 1

for t in threads:
    t.join()

print('End of Main.')
