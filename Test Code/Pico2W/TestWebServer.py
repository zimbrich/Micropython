#-----------------------------------------
# Sample code - AI Generated and corrected
# David J Zimbrich        17-APR-2026
# MicroPython 1.28.0
#-----------------------------------------
from microdot import Microdot
import mm_wlan

# ====== USER CONFIGURATION ======
SSID = "zimbrich-IoT"
PASSWORD = "65dd3d35b2"
#PORT = 80
# ================================

print("Connecting to Wi-Fi...")
app = Microdot()
mm_wlan.connect_to_network(SSID, PASSWORD)

@app.route('/')

def index(request):
    return 'Hello from Pico W at Zimbrich Home'

app.run(port=80)
