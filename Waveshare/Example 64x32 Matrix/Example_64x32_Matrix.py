# Waveshare Pico RGB Matrix P3 64x32 Example
# Tested with MicroPython firmware from Waveshare
# Make sure to copy pico_rgb_matrix.py to your Pico before running

import time
from machine import Pin
import pico_rgb_matrix as rgb

# Create display object
# Parameters: width, height, panel chain length (usually 1)
display = rgb.PicoRGBMatrix(64, 32)

# Clear the display
display.fill(0)  # Fill with black
display.show()

# Draw some text
display.text("Hello!", 0, 0, rgb.color565(255, 0, 0))   # Red text
display.text("Waveshare", 0, 10, rgb.color565(0, 255, 0))  # Green text
display.show()

time.sleep(2)

# Simple animation: moving pixel
x = 0
while True:
    display.fill(0)  # Clear screen
    display.pixel(x, 16, rgb.color565(0, 0, 255))  # Blue pixel
    display.show()
    x = (x + 1) % 64
    time.sleep(0.05)
