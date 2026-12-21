
import sys

if len(sys.argv) != 3:
    print("Usage: python expert_system.py <min_temp> <max_temp>")
    sys.exit(1)

min_temperature = float(sys.argv[1])
max_temperature = float(sys.argv[2])

if min_temperature >= max_temperature:
    print("Invalid temperature thresholds")
    sys.exit(1)

indoor_temp = None
ac_state = "off"

for line in sys.stdin:
    external_temp = float(line.strip())

    if indoor_temp is None:
        indoor_temp = external_temp

    # Cooling logic
    if ac_state == "cooling":
        if indoor_temp > max_temperature - 1:
            indoor_temp -= 0.5
            action = "cooling"
        else:
            ac_state = "off"
            action = "nothing"

    # Heating logic
    elif ac_state == "heating":
        if indoor_temp < min_temperature + 1:
            indoor_temp += 0.5
            action = "heating"
        else:
            ac_state = "off"
            action = "nothing"

    # AC is off
    else:
        if indoor_temp > max_temperature:
            ac_state = "cooling"
            indoor_temp -= 0.5
            action = "cooling"

        elif indoor_temp < min_temperature:
            ac_state = "heating"
            indoor_temp += 0.5
            action = "heating"

        else:
            action = "nothing"

            if indoor_temp < external_temp:
                indoor_temp += 0.25
            elif indoor_temp > external_temp:
                indoor_temp -= 0.25

    print(f"{external_temp} - {action} - {indoor_temp}", flush=True)
