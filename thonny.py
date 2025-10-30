import network
from machine import Pin, ADC
from time import sleep
import dht

# ==========================
# ✅ WiFi Configuration
# ==========================
WIFI_SSID = "Realme 8 5G"
WIFI_PASSWORD = "12345678"

def connect_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if not wlan.isconnected():
        print("Connecting to WiFi...")
        wlan.connect(WIFI_SSID, WIFI_PASSWORD)

        timeout = 10
        while not wlan.isconnected() and timeout > 0:
            print(".", end="")
            sleep(1)
            timeout -= 1

    if wlan.isconnected():
        print("\n✅ Connected to WiFi")
        print("📌 IP Address:", wlan.ifconfig()[0])
    else:
        print("\n❌ WiFi Connection Failed")

connect_wifi()

# ==========================
# ✅ Sensor Setup
# ==========================
dht_sensor = dht.DHT22(Pin(4))
mq135 = ADC(Pin(34))
mq135.atten(ADC.ATTN_11DB)

def interpret_air_quality(val):
    if val < 600:
        return "🌱 Excellent Air (Low CO2/VOC)"
    elif val < 1000:
        return "✅ Good Air Quality"
    elif val < 1500:
        return "⚠ Moderately Polluted"
    elif val < 2000:
        return "🚨 Unhealthy - Ventilation Needed"
    else:
        return "☠ Dangerous - Very Poor!"

# ==========================
# ✅ Main Loop
# ==========================
while True:
    try:
        dht_sensor.measure()
        temp = dht_sensor.temperature()
        hum = dht_sensor.humidity()

        air_value = mq135.read()
        status = interpret_air_quality(air_value)

        print("===============================")
        print("🌡 Temperature: {:.1f}°C".format(temp))
        print("💧 Humidity: {:.1f}%".format(hum))
        print("🌫 AQI (Analog Value):", air_value)
        print("===============================")

        sleep(2)

    except Exception as e:
        print("Sensor Error:", e)
        sleep(2)