import requests
from datetime import datetime

class City:
    def __init__(self, name, lat, long, units="metric"):
        self.name = name
        self.lat = lat
        self.long = long
        self.units = units
        self.get_data()

    def get_data(self):
        try:
            response = requests.get(
                f"https://api.openweathermap.org/data/2.5/forecast?lat={self.lat}&lon={self.long}&units={self.units}&appid=2d1066363ad5b0c0085f50a8adc983cf"
            )
        except:
            print("No internet access :(")
            return

        self.response_json = response.json()

        # Current temperature is in the first forecast entry
        self.temp = self.response_json["list"][0]["main"]["temp"]

        # Get today’s date
        today = datetime.utcnow().date()

        # Collect today’s min/max from all 3-hour forecasts
        temps_today = []
        for forecast in self.response_json["list"]:
            forecast_time = datetime.utcfromtimestamp(forecast["dt"]).date()
            if forecast_time == today:
                temps_today.append(forecast["main"]["temp"])

        
        self.temp_min = min(temps_today) if temps_today else self.temp
        self.temp_max = max(temps_today) if temps_today else self.temp

    def temp_print(self):
        units_symbol = "C"
        if self.units == "imperial":
            units_symbol = "F"
        print(f"In {self.name} it is currently {self.temp}° {units_symbol}")
        print(f"In {self.name} minimum temperature today is {self.temp_min}° {units_symbol}")
        print(f"In {self.name} maximum temperature today is {self.temp_max}° {units_symbol}")


# Example usage
my_city = City("Tokyo", 35.6764, 139.650)
my_city.temp_print()

vacation_city = City("Portland", 45.5152, -122.6784, units="imperial")
vacation_city.temp_print()
