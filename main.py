choice = ""

while choice != "5":

    print("\nHOME ENERGY MONITOR")
    print("1. Add Appliance")
    print("2. View Appliances")
    print("3. Search Appliance")
    print("4. Update Appliance")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Add Appliance")

    elif choice == "2":
        print("View Appliances")

    elif choice == "3":
        print("Search Appliance")

    elif choice == "4":
        print("Update Appliance")

    elif choice == "5":
        print("See you!") 

    else:
        print("Invalid choice. Please try again.")                   