import math
import os
import requests
import re
from geopy.geocoders import Nominatim

class ISSData:

    def __init__(self):
        self.session = requests.Session()
        self.world_grid = self.load_ascii_map()
        self.lat = 0.0
        self.lon = 0.0
        self.alt = 0.0
        self.vel = 0.0
        self.vis = ""
        self.geolocator = Nominatim(user_agent="my_geopy")
        self.country = ""

    async def get_data(self):
        try:
            req = self.session.get("https://api.wheretheiss.at/v1/satellites/25544").json()
            self.lat = req["latitude"]
            self.lon = req["longitude"]
            self.alt = req["altitude"]
            self.vel = req["velocity"]
            self.vis = req["visibility"]
            found_country = True
            try:
                location = self.geolocator.reverse(str(self.lat)[:-6] + "," + str(self.lon)[:-6], language="en")
            except:
                found_country = False

            if found_country:
                if location is not None:
                    self.country = location.raw['address']['country']
                else:
                    self.country = "overseas"
            else:
                self.country = "..."
        except:
            pass


    def load_ascii_map(self) -> list[list[str]]:
        with open('world.txt', 'r') as world:
            lines = [line.rstrip("\r\n") for line in world]

        max_width = max((len(line) for line in lines), default=0)
        grid = [list(line.ljust(max_width)) for line in lines]
        return grid

    def render_grid(self) -> str:
        return "\n".join("".join(row) for row in self.world_grid)


issdata = ISSData()

def getISSData():
    return issdata

