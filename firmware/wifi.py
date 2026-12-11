import network
import time

from secrets import WIFI_SSID, WIFI_PASSWORD


def connect_wifi(timeout=30):

    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)

    if wlan.isconnected():
        return wlan

    print("Connecting to Wi-Fi...")

    wlan.connect(WIFI_SSID, WIFI_PASSWORD)

    start = time.ticks_ms()

    while not wlan.isconnected():

        if time.ticks_diff(time.ticks_ms(), start) >= timeout * 1000:
            raise OSError("Wi-Fi connection timed out")

        time.sleep(1)

    print("Wi-Fi connected")
    print("IP address:", wlan.ifconfig()[0])

    return wlan