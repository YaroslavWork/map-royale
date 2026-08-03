import arcade

from .map_generator import download_map_image
from .settings import *

class App(arcade.Window):
    def __init__(self):
        # Window init
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)

        # Map init
        download_map_image(MAPBOX_TOKEN, STYLE, LATITUDE, LONGITUDE, ZOOM, SCREEN_WIDTH, SCREEN_HEIGHT)

        # Background color

        self.background_map = arcade.load_texture(SAVING_MAP)

    def setup(self):
        pass


    def on_draw(self):

        self.clear()

        arcade.draw_texture_rect(self.background_map, arcade.Rect(0, 0, 100, 100, SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))