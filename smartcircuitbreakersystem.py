import time
import random


def send_security_alert(reason):
    print("\n[NOTIFICATION SYSTEM]")
    print(f"-> ALERT: Security system triggered! Reason: {reason}")


max_amps = 50.0
max_temperature = 75

is_manually_off = False
is_breaker_active = True

print("Smart Circuit Breaker System Active")
time.sleep(1)

while True:
    if is_manually_off:
        is_breaker_active = False
        print("Breaker Closed Manually.")
        break

    current_amps = random.uniform(40.0, 55.0)
    current_temperature = random.uniform(60.0, 80.0)

    print(f"\n[Status] Ampere: {current_amps:.1f}A | Temperature: {current_temperature:.1f}°C")

    if current_amps > max_amps:
        print("WARNING! Over amps detected!")
        is_breaker_active = False
        send_security_alert(f"Over Amperage ({current_amps:.1f}A)")
    elif current_temperature > max_temperature:
        print("WARNING! Over temperature detected!")
        is_breaker_active = False
        send_security_alert(f"Over Temperature ({current_temperature:.1f}°C)")
    else:
        print("System Stable. Everything is fine.")
        is_breaker_active = True

    if not is_breaker_active and not is_manually_off:
        print("Breaker Tripped - Power Cut for safety reasons!")
        break

    time.sleep(1.5)







