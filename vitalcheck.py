# VitalCheck CLI App

def check_heart_rate(hr):
    if hr < 60:
        return "Warning: Low heart rate (Bradycardia)"
    elif 60 <= hr <= 100:
        return "Normal heart rate"
    else:
        return "Emergency: High heart rate (Tachycardia)"


def check_temperature(temp):
    if temp < 36.0:
        return "Warning: Low temperature"
    elif 36.0 <= temp <= 37.5:
        return "Normal temperature"
    else:
        return "Emergency: High temperature (Fever)"


def check_oxygen(spo2):
    if spo2 >= 95:
        return "Normal oxygen level"
    elif 90 <= spo2 < 95:
        return "Warning: Low oxygen level"
    else:
        return "Emergency: Dangerously low oxygen level"


def main():
    print("=== VitalCheck ===")

    try:
        hr = int(input("Enter heart rate (bpm): "))
        temp = float(input("Enter temperature (°C): "))
        spo2 = int(input("Enter oxygen saturation (%): "))

        print("\nResults:")
        print(check_heart_rate(hr))
        print(check_temperature(temp))
        print(check_oxygen(spo2))

        if hr > 100 or temp > 37.5 or spo2 < 90:
            print("\n🚨 EMERGENCY: Seek medical help immediately.")
        else:
            print("\n✅ Status: Stable")

    except ValueError:
        print("Invalid input. Please enter numbers only.")


if __name__ == "__main__":
    main()