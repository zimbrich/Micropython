from machine import Pin
from utime import sleep
import _thread

switch = Pin(2, Pin.IN, Pin.PULL_UP)

def core0():
    x = 0
    while True:
        x += 1
        print(x)
        sleep(1)
        
def core1():
    while True:
        if switch.value() == 0:
            print('Button pressed...')
            sleep(0.2)
            
_thread.start_new_thread(core1, ( ))
core0()
