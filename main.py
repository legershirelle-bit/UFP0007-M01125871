import csv
from appliances import Fridge, AirConditioner


def load_data():

    loaded_appliances = []

    try:
        with open("data.csv", mode="r", newline="") as file:

            reader = csv.reader(file)

            for row in reader:

                if len(row) < 4:
                    continue

                appliance_type = row[0]
                name = row[1]
                hoursUsed = float(row[2])
                powerRating = float(row[3])

                if appliance_type == "Fridge":
                    loaded_appliances.append(
                        Fridge(name, hoursUsed, powerRating)
                    )

                elif appliance_type == "Air Conditioner":
                    loaded_appliances.append(
                        AirConditioner(name, hoursUsed, powerRating)
                    )

    except FileNotFoundError:
        print("No existing data found.")

    return loaded_appliances


appliances = load_data()


def save_data():

    with open("data.csv", mode="w", newline="") as file:

        writer = csv.writer(file)

        for appliance in appliances:

            if isinstance(appliance, Fridge):

                writer.writerow([
                    "Fridge",
                    appliance.get_name(),
                    appliance.get_hours_used(),
                    appliance.get_power_rating()
                ])

            elif isinstance(appliance, AirConditioner):

                writer.writerow([
                    "Air Conditioner",
                    appliance.get_name(),
                    appliance.get_hours_used(),
                    appliance.get_power_rating()
                ])


choice = ""

while choice != "6":

    print("\nHOME ENERGY MONITOR")
    print("1. Add Appliance")
    print("2. View Appliances")
    print("3. Search Appliance")
    print("4. Update Appliance")
    print("5. Calculate Energy Consumption")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        print("1. Fridge")
        print("2. Air Conditioner")

        applianceType = input("Choose appliance type: ")

        if applianceType == "1":

            name = input("Enter appliance name: ")

            try:
                hoursUsed = float(input("Enter hours used: "))
                powerRating = float(input("Enter power rating: "))

            except ValueError:
                print("Please enter numbers only.")
                continue

            fridge = Fridge(name, hoursUsed, powerRating)

            appliances.append(fridge)

            print("Fridge added.")

        elif applianceType == "2":

            name = input("Enter appliance name: ")

            try:
                hoursUsed = float(input("Enter hours used: "))
                powerRating = float(input("Enter power rating: "))

            except ValueError:
                print("Please enter numbers only.")
                continue

            ac = AirConditioner(name, hoursUsed, powerRating)

            appliances.append(ac)

            print("Air Conditioner added.")

        else:
            print("Invalid appliance type.")

    elif choice == "2":

        if len(appliances) == 0:

            print("No appliances added yet.")

        else:

            print("Appliances:")

            for appliance in appliances:
                appliance.display_info()
                print()

    elif choice == "3":

        name = input("Enter appliance name to search: ")

        found = False

        for appliance in appliances:

            if appliance.get_name() == name:

                appliance.display_info()
                found = True

        if not found:
            print("Appliance not found.")

    elif choice == "4":

        name = input("Enter appliance name to update: ")

        found = False

        for appliance in appliances:

            if appliance.get_name() == name:

                try:
                    hoursUsed = float(input("Enter new hours used: "))
                    powerRating = float(input("Enter new power rating: "))

                except ValueError:
                    print("Please enter numbers only.")
                    continue

                appliance.set_hours_used(hoursUsed)
                appliance.set_power_rating(powerRating)

                print("Appliance updated.")

                found = True

        if not found:
            print("Appliance not found.")

    elif choice == "5":

        if len(appliances) == 0:

            print("No appliances added yet.")

        else:

            electricityRate = 8

            for appliance in appliances:

                energyConsumption = appliance.calculate_energy()

                cost = energyConsumption * electricityRate

                print("Name:", appliance.get_name())
                print("Energy Consumption:", energyConsumption, "kWh")
                print("Cost: Rs", cost)
                print()

    elif choice == "6":

        save_data()

        print("Data saved.")
        print("See you!")

    else:
        print("Invalid choice.")