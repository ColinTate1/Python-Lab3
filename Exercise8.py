import asyncio


async def summation(pid, values):
    total = 0
    for n in values:
        await asyncio.sleep(1)
        print('{}: {}'.format(pid, n))
        total += n
    return total

loop = asyncio.get_event_loop()
tasks = [
    loop.create_task(summation(1, [5, 9, 23, 9919, 1, 44, 6])),
    loop.create_task(summation(2, [555, 333, 222, 81, 17, 982, 389]))
]

results, _ = loop.run_until_complete(asyncio.wait(tasks))
loop.close()

total = 0
for r in results:
    total += r.result()

print('Total: {}'.format(total))
