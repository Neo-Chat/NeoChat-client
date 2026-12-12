from ..storage.server import SERVERS, addServer, Server, updateServer, configStoregeServer, serverSet, isConectGet, isConectSet
from ..language import LAN, getLan
from ..config import FONT_TEXT
from typing import Callable

import asyncio
import PyForge.pfmath.container as con
from PyForge.easel import Scene, PfObject
from PyForge.widget.text import TextLine

from PyForge.font.ttf import Font

print(getLan("server", "Server-selection"))

class ServerMenu(Scene):
    def __init__(self, page):
        super().__init__(page)

        self.append(con.EmbeddedSceneAuto(page, con.Column(page, [
            con.Container(page, con.Column(page, [
                            con.Container(page, TextLine(page, (0, 0), FONT_TEXT, getLan("server", "Server-selection"), 50), size_w=1, size_h=50) # надпись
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