import math
import os
import requests
import re
import json
from geopy.geocoders import Nominatim
from datetime import date, datetime
from bs4 import BeautifulSoup
from PIL import Image

class ISSData:

    def __init__(self):
        self.session = requests.Session()
        self.world_grid = self.load_ascii_map()
        self.width_world = len(self.world_grid[0])
        self.heigth_world = len(self.world_grid)
        self.lat = 0.0
        self.lon = 0.0
        self.alt = 0.0
        self.vel = 0.0
        self.vis = ""
        self.iss_ascii = "|-|-|"
        self.geolocator = Nominatim(user_agent="my_geopy")
        self.country = ""
        self.years, self.months, self.days = self.calc_space_time()
        self.patch_image = self.load_patch()
        self.crew = self.scrap_wikipedia()

    async def get_data(self):
        try:
            req = self.session.get("https://api.wheretheiss.at/v1/satellites/25544").json()
            self.lat = req["latitude"]
            self.lon = req["longitude"]
            self.alt = req["altitude"]
            self.vel = req["velocity"]
            self.vis = req["visibility"]
            
            self.show_iss()
            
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

    def show_iss(self):
        col = int((self.lon + 180.0) / 360.0 * self.width_world)
        row = int((90.0 - self.lat) / 180.0 * self.heigth_world)
        self.world_grid = self.load_ascii_map()
        i = -2
        for c in self.iss_ascii:    
            if col+i < self.width_world:
                self.world_grid[row][col+i] = c
            else:
                self.world_grid[row][col+i-self.width_world] = c
            i += 1

    def load_ascii_map(self) -> list[list[str]]:
        with open('world.txt', 'r') as world:
            lines = [line.rstrip("\r\n") for line in world]

        max_width = max((len(line) for line in lines), default=0)
        grid = [list(line.ljust(max_width)) for line in lines]
        return grid

    def render_grid(self) -> str:
        return "\n".join("".join(row) for row in self.world_grid)

    def calc_space_time(self):
        launchdate = date(1998, 11, 20)
        days_delta = date.today() - launchdate
        total_days = days_delta.days
        years = total_days // 365
        left_days = total_days % 365
        months = left_days // 12
        days = left_days % 12
        return str(years), str(months), str(days)

    def scrap_wikipedia(self):
        url ="https://en.wikipedia.org/wiki/List_of_International_Space_Station_expeditions"
        headers = {
            "User-Agent": "Mozilla/5.0"
        }
        page = requests.get(url, headers=headers)
        soup = BeautifulSoup(page.content, 'html.parser')
        crew = ""
        date_pattern = "[0-9]{1,2}\\s[a-zA-Z]*\\s[0-9]{4}"
        id_dict = [
            {"id_flight": "mwDRc", "id_astr": "mwDQk", "dep": True},
            {"id_flight": "mwDSs", "id_astr": "mwDR0", "dep": True},
            {"id_flight": "mwDT4", "id_astr": "mwDTI", "dep": False},
            {"id_flight": "mwDU4", "id_astr": "mwDUU", "dep": False},

        ]
        for d in id_dict:
            match = re.search(date_pattern, soup.find(id=d["id_flight"]).text)
            if match:
                flight = match.group()
                date_flight = datetime.strptime(flight, "%d %B %Y").date()
                if (date.today() <= date_flight and d["dep"] == True) or (date.today() > date_flight and d["dep"] == False):
                    astronauts_container = soup.find(id=d["id_astr"])
                    a_tags = astronauts_container.find_all('a')
                    for a in a_tags:
                        crew_member = re.sub("\\[.*]", "(Commander)", a.text)
                        crew += crew_member + "\n"
        return crew
        

    def load_patch(self):
        with open("missions.json", "r") as file:
            missions = json.load(file)
        mission_number = ""
        for m in missions:
            if date.fromisoformat(m["enddate"]) >= date.today():
                mission_number = m["number"]

        if mission_number != "":
            patch_image = Image.open("mission_" + mission_number + ".png").resize((200, 200))
            return patch_image

        return Image.open("iss.png").resize((200,200))


issdata = ISSData()

def getISSData():
    return issdata

