#-------------------------
# LED Strip Sequencer
# MicroPython
#-------------------------
import machine
from ws2812 import WS2812
import time

ws = WS2812(machine.Pin(0),8)

# Number = brightness level 0-255
#red = [255,0,0]
# green = [0,255,0]
# blue = [0,0,255]
# yellow = [255,255,0]
# magenta = [255,0,255]
# cyan = [0,255,255]
# white = [255,255,255]
# orange = [255,165,0]

red = [63,0,0]
green = [0,63,0]
blue = [0,0,63]
yellow = [63,63,0]
magenta = [63,0,63]
cyan = [0,63,63]
white = [63,63,63]

color = [red, green, blue, yellow, magenta, cyan, white]
duration = 60
count = -1

while True:
    count += 1
    if count >= 7:
        count=0
    print(count)
                       
    ws[0] = (color[count])  #color
    ws[1] = ([0,0,0])  #off
    ws[2] = ([0,0,0])  #off
    ws[3] = ([0,0,0])  #off
    ws[4] = ([0,0,0])  #off
    ws[5] = ([0,0,0])  #off
    ws[6] = ([0,0,0])  #off
    ws[7] = ([0,0,0])  #off
    ws.write()
    time.sleep_ms(duration)
    
    ws[0] = ([0,0,0])  #off
    ws[1] = (color[count])  #color
    ws[2] = ([0,0,0])  #off
    ws[3] = ([0,0,0])  #off
    ws[4] = ([0,0,0])  #off
    ws[5] = ([0,0,0])  #off
    ws[6] = ([0,0,0])  #off
    ws[7] = ([0,0,0])  #off
    ws.write()
    time.sleep_ms(duration)
     
    ws[0] = ([0,0,0])  #off
    ws[1] = ([0,0,0])  #off
    ws[2] = (color[count])  #color
    ws[3] = ([0,0,0])  #off
    ws[4] = ([0,0,0])  #off
    ws[5] = ([0,0,0])  #off
    ws[6] = ([0,0,0])  #off
    ws[7] = ([0,0,0])  #off
    ws.write()
    time.sleep_ms(duration)
     
    ws[0] = ([0,0,0])  #off
    ws[1] = ([0,0,0])  #off
    ws[2] = ([0,0,0])  #off
    ws[3] = (color[count])  #color
    ws[4] = ([0,0,0])  #off
    ws[5] = ([0,0,0])  #off
    ws[6] = ([0,0,0])  #off
    ws[7] = ([0,0,0])  #off
    ws.write()
    time.sleep_ms(duration)
     
    ws[0] = ([0,0,0])  #off
    ws[1] = ([0,0,0])  #off
    ws[2] = ([0,0,0])  #off
    ws[3] = ([0,0,0])  #off
    ws[4] = (color[count])  #color
    ws[5] = ([0,0,0])  #off
    ws[6] = ([0,0,0])  #off
    ws[7] = ([0,0,0])  #off
    ws.write()
    time.sleep_ms(duration)
     
    ws[0] = ([0,0,0])  #off
    ws[1] = ([0,0,0])  #off
    ws[2] = ([0,0,0])  #off
    ws[3] = ([0,0,0])  #off
    ws[4] = ([0,0,0])  #off
    ws[5] = (color[count])  #color
    ws[6] = ([0,0,0])  #off
    ws[7] = ([0,0,0])  #off
    ws.write()
    time.sleep_ms(duration)
      
    ws[0] = ([0,0,0])  #off
    ws[1] = ([0,0,0])  #off
    ws[2] = ([0,0,0])  #off
    ws[3] = ([0,0,0])  #off
    ws[4] = ([0,0,0])  #off
    ws[5] = ([0,0,0])  #off
    ws[6] = (color[count])  #color
    ws[7] = ([0,0,0])  #off
    ws.write()
    time.sleep_ms(duration)
       
    ws[0] = ([0,0,0])  #off
    ws[1] = ([0,0,0])  #off
    ws[2] = ([0,0,0])  #off
    ws[3] = ([0,0,0])  #off
    ws[4] = ([0,0,0])  #off
    ws[5] = ([0,0,0])  #off
    ws[6] = ([0,0,0])  #off
    ws[7] = (color[count])  #color
    ws.write()
    time.sleep_ms(duration*3)