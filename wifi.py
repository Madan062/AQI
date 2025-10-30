import network
import time

def connect_wifi(ssid, password):
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if not wlan.isconnected():
        print("Connecting to WiFi...")
        wlan.connect(ssid, password)

        timeout = 10  # seconds
        start = time.time()
        while not wlan.isconnected():
            if time.time() - start >= timeout:
                print("Connection Timeout, WiFi not connected!")
                return False
            time.sleep(1)

    print("Connected to WiFi!")
    print("IP Address:", wlan.ifconfig()[0])
    return True