voltage = float(input("Enter battery voltage (V): "))
current = float(input("Enter current draw (A): "))

power = voltage * current

print(f"Power: {power:.2f} W")