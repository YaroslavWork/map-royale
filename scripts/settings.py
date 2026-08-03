import os
from dotenv import load_dotenv

load_dotenv()

# Window
SCREEN_WIDTH = 1080
SCREEN_HEIGHT = 720
SCREEN_TITLE = "Empty Screen"

# Map Generator
MAPBOX_TOKEN = os.getenv("MAPBOX_TOKEN")
STYLE = "dark-v11"
LATITUDE = 51.5074
LONGITUDE = -0.1278
ZOOM = 15

SAVING_MAP = "maps/map.png"

COLORS = {
    "background": (23, 23, 23),
}