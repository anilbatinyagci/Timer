import time

my_time = int(input("Enter the time in seconds:"))
extra_time = my_time + 1
for x in reversed(range(1,extra_time)):
    print(x)

    time.sleep(1)

print("TIME IS UP !")