from datetime import datetime as datetime

def counter(time_limit):
    start = datetime.now()
    counter = 0

    while counter < time_limit:
        now = datetime.now()
        diff = (now - start).seconds

        if diff > counter:
            counter = diff
            print(counter)

    print(f"{time_limit} seconds up!")

counter(10)
