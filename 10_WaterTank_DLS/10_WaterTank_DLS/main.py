def controller(level):
    if not 0 <= level <= 100:
        raise ValueError("Tank level must be between 0 and 100.")
    if level < 25:
        return "PUMP ON – low level"
    if level >= 90:
        return "PUMP OFF – tank nearly full"
    return "PUMP OFF – level is within the safe range"

if __name__ == "__main__":
    print("Water Tank Decision Logic Simulation")
    try:
        level = float(input("Enter tank level (0-100%): "))
        print(controller(level))
    except ValueError as error:
        print("Input error:", error)
