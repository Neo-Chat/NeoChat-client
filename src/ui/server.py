from ..storage.server import SERVERS, addServer, Server, updateServer, configStoregeServer, serverSet, isConectGet, isConectSet
from ..language import LAN, getLan
from ..config import FONT_TEXT, IMAGES
from typing import Callable


import sdl2
import os
import PyForge.pfmath.container as con
from PyForge.easel import Scene, PfObject, Surface, PfObjectIMG
from PyForge.widget.text import TextLine
from PyForge.widget.input import InputLine
from PyForge.widget.button import Button
from PyForge.base.logger import printError
from PyForge.font.ttf import Font
from PyForge.easel.transform import scale

from .generator import LoadSVG, genStrokePanel

class SearchInput(PfObjectIMG):
    def __init__(self, page, font, titl = "", *args, **kvargs):
        super().__init__(page, (0, 0), Surface((0, 0)), *args, **kvargs)
        self.surface = scale(LoadSVG(os.path.join(IMAGES, "button", "search_24dp.svg")), (26, 26))
        self.input = InputLine(page, (50, 50), 200, font, ' ',  24)

    def draw(self, win):
        win.blit(self.img, self.left_top)
        win.blit(self.surface, (self.left+7, self.top+7))

    @property
    def width_height(self):
        return super().width_height

    @width_height.setter
    def width_height(self, width_height):
        PfObject.width_height.fset(self, width_height)
        del self.img
        self.img = genStrokePanel(self.width_height)

class ButtonRefresh(Button):
    def __init__(self, page):
        surface = scale(LoadSVG(os.path.join(IMAGES, "button", "refresh_24dp.svg")), (26, 26))
        super().__init__(page, (0, 0), surface)

    def measure(self, avail_w, avail_h):
        return self.width_height

class ServerMenu(Scene):
    def __init__(self, page):
        super().__init__(page)

        self.append(con.EmbeddedSceneAuto(page, con.Column(page, [
            con.Container(page, con.Column(page, [
                            con.Container(page, TextLine(page, (0, 0), FONT_TEXT, getLan("server", "Server-selection"), 24), size_w=1, size_h=40, align=(0, 0.5)), # надпись
                            con.Container(page, 
                                        con.Row(page, [con.Container(page, SearchInput(page, FONT_TEXT, ""), size_w=con.FLEX),
                                                       con.Container(page, PfObject(page, (0, 0), (0, 0)), size_w=150),
                                                       con.Container(page, PfObject(page, (0, 0), (0, 0)), size_w=150),
                                                       con.Container(page, ButtonRefresh(page), size_w=50)] 
                                                
                                                ), size_w=1, size_h=60, align=con.TOP_LEFT, padding=10)
                            ]),
                           size_w=1.0, size_h=100),

            con.Container(page, con.Column(page, [
                con.Container(page, PfObject(page, (0, 0), (0, 0)),
                              size_w=1.0, size_h=con.FLEX),
                con.Container(page, PfObject(page, (0, 0), (0, 0)),
                              size_w=1.0, size_h=50),
            ], align_h=con.ALIGN_STRETCH),
               size_w=1.0, size_h=con.FLEX),
        ], padding=5), (0, 0), page.size))