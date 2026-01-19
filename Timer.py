import time #Zaman hesaplama modülü
import winsound #Windows ses modülü

my_time = int(input("Enter the time in seconds:"))
total_time = my_time

#Geri sayım döngüsü
for x in range(my_time,0,-1):
    seconds = x % 60
    minutes = (x // 60) % 60
    hours = (x // 3600) % 24
#İlerleme Çubuğu eklemesi
    bar_length = 20
    filled_length = int(bar_length * x // total_time)
    bar = "█" * filled_length + '-' * (bar_length - filled_length)

# Zaman formatı ve ilerleme çubuğunu yazdırma
    print(f"{hours:02}:{minutes:02}:{seconds:02}" + f" |{bar}|", end="\r")

    time.sleep(1)

print("\n" + "—" * 30)
print("TIME IS UP! WAKE UP!")
print("—" * 30)
winsound.Beep(500, 1000)  # 500 Hz frekansında 1 saniye Beep sesi