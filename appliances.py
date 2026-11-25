class Appliance:

    def __init__(self, name, hours_used, power_rating):
        self.__name = name
        self.__hours_used = hours_used
        self.__power_rating = power_rating

    def get_name(self):
        return self.__name

    def set_hours_used(self, hours_used):
        self.__hours_used = hours_used

    def set_power_rating(self, power_rating):
        self.__power_rating = power_rating

    def get_hours_used(self):
       return self.__hours_used

    def get_power_rating(self):
       return self.__power_rating

    def calculate_energy(self):
        return self.__hours_used * self.__power_rating

    def display_info(self):
        print("Name:", self.__name)
        print("Hours Used:", self.__hours_used)
        print("Power Rating:", self.__power_rating)

class Fridge(Appliance):

    def display_info(self):
        print("---FRIDGE ---")
        super().display_info()


class AirConditioner(Appliance):

    def display_info(self):
        print("--- AIR CONDITIONER ---")
        super().display_info()
 



