def irrigation_decision(moisture, rain_expected, temperature):
    if not 0 <= moisture <= 100:
        raise ValueError("Moisture must be between 0 and 100.")
    if rain_expected:
        return "Wait: rain is expected."
    if moisture < 30 and temperature >= 25:
        return "Irrigation recommended: soil is dry."
    if moisture < 40:
        return "Consider a short irrigation cycle and recheck."
    return "No irrigation needed now."

if __name__ == "__main__":
    try:
        moisture = float(input("Soil moisture (0-100%): "))
        rain = input("Rain expected? (yes/no): ").lower().strip() == "yes"
        temp = float(input("Temperature in Celsius: "))
        print("SmartFarm AI:", irrigation_decision(moisture, rain, temp))
    except ValueError as error:
        print("Input error:", error)
