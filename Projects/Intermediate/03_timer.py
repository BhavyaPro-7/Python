import time
# time.sleep(3)             By this the print will run after 3 secounds of running the program
# print("Times Up!!")

my_time=int(input("Enter the time in secounds: "))
for x in reversed(range(1,my_time+1,)):
    secounds=x % 60
    minutes=int(x/60) % 60
    hours=int(x/3600) 
    print(f"{hours:02}:{minutes:02}:{secounds:02}")
    time.sleep(1)

print("Time's Up!!")