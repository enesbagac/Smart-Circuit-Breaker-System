import time

def send_security_alert(reason):
    print("\n[NOTIFICATION SYSTEM]")
    print(f"-> ALERT: Security system triggered! Reason: {reason}")

max_amps = 50.0
max_temperature = 75

current_amps = 51
current_temperature = 63.9

is_manually_off = False
is_breaker_active = True

print("Smart Circuit Breaker System Active")
time.sleep(2)

while True:
    if is_manually_off:
        is_breaker_active = False
        print("Breaker Closed Manually.")
        break
    else:
        if current_amps > max_amps:
            print("WARNING! Over amps detected!")
            is_breaker_active = False
            send_security_alert("Over Amperage")
        elif current_temperature > max_temperature:
            print("WARNING! Over temperature detected!")
            is_breaker_active = False
            send_security_alert("Over Temperature")
        else:
            print("System Stable.")
            is_breaker_active = True

    if not is_breaker_active and not is_manually_off:
        print("Breaker Tripped - Power Cut for safety reasons!")
        break

    time.sleep(2)







