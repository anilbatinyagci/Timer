import time

my_time = int(input("Enter the time in seconds:"))
extra_time = my_time + 1
for x in reversed(range(1,extra_time)):
    seconds = x % 60
    minutes = (x // 60) % 60
    hours = (x // 3600) % 24

    print(f"{hours:02}:{minutes:02}:{seconds:02}" , end="\r")

    time.sleep(1)

print("TIME IS UP !")