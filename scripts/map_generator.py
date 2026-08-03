import requests
import io
import os
from dotenv import load_dotenv

from .settings import SCREEN_WIDTH, SCREEN_HEIGHT, SAVING_MAP


load_dotenv()


def download_map_image(token, style, latitude, longitude, zoom, width, height):
    url = f"https://api.mapbox.com/styles/v1/mapbox/{style}/static/{longitude},{latitude},\
        {zoom},0,0/{width}x{height}?access_token={token}"

    print("Downloading map image...")
    response = requests.get(url)

    if response.status_code == 200:
        with open(SAVING_MAP, "wb") as f:
            f.write(response.content)
        print("Map image downloaded successfully.")
    else:
        print(f"Error: {response.status_code} - {response.text}")