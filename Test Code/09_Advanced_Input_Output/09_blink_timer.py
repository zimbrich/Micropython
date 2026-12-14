from machine import Pin, Timer
from utime import sleep

led = Pin('LED', Pin.OUT)
button = Pin(2, Pin.IN, Pin.PULL_UP)

def tick(timer):
    global led
    led.toggle()
    
Timer().init(freq=2, mode=Timer.PERIODIC, callback=tick)

x = 0

while True:
    print(x)
    x += 1
    sleep(1.2)
    
