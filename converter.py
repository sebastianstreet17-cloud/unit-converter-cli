"""Simple unit converter CLI."""

CONVERSIONS = {
    "km_to_miles": 0.621371,
    "miles_to_km": 1.60934,
    "kg_to_lbs": 2.20462,
    "lbs_to_kg": 0.453592,
    "celsius_to_fahrenheit": None,  # handled separately
    "fahrenheit_to_celsius": None,  # handled separately
}


def km_to_miles(km: float) -> float:
    return km * CONVERSIONS["km_to_miles"]


def miles_to_km(miles: float) -> float:
    return miles * CONVERSIONS["miles_to_km"]


def kg_to_lbs(kg: float) -> float:
    return kg * CONVERSIONS["kg_to_lbs"]


def lbs_to_kg(lbs: float) -> float:
    return lbs * CONVERSIONS["lbs_to_kg"]


def celsius_to_fahrenheit(c: float) -> float:
    return (c * 9 / 5) + 32


def fahrenheit_to_celsius(f: float) -> float:
    return (f - 32) * 5 / 9


def main():
    print("Unit Converter")
    print("--------------")
    print("1. km → miles")
    print("2. miles → km")
    print("3. kg → lbs")
    print("4. lbs → kg")
    print("5. °C → °F")
    print("6. °F → °C")

    choice = input("\nChoose a conversion (1-6): ").strip()
    value = float(input("Enter value: ").strip())

    if choice == "1":
        print(f"{value} km = {km_to_miles(value):.4f} miles")
    elif choice == "2":
        print(f"{value} miles = {miles_to_km(value):.4f} km")
    elif choice == "3":
        print(f"{value} kg = {kg_to_lbs(value):.4f} lbs")
    elif choice == "4":
        print(f"{value} lbs = {lbs_to_kg(value):.4f} kg")
    elif choice == "5":
        print(f"{value}°C = {celsius_to_fahrenheit(value):.4f}°F")
    elif choice == "6":
        print(f"{value}°F = {fahrenheit_to_celsius(value):.4f}°C")
    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()
