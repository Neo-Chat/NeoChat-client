from ..storage.server import SERVERS, addServer, Server, updateServer, configStoregeServer, serverSet, isConectGet, isConectSet
from ..language import LAN, getLan
from typing import Callable

import asyncio
import PyForge.pfmath.container as con
from PyForge.easel import Scene, PfObject

class ServerMenu(Scene):
    def __init__(self, page):
        super().__init__(page)

        self.append(con.EmbeddedSceneAuto(page, con.Column(page, [
            con.Container(page, PfObject(page, (0, 0), (0, 0)),
                          size_w=1.0, size_h=100, bgcolor=(12, 12, 12)),
            con.Container(page, con.Column(page, [
                con.Container(page, PfObject(page, (0, 0), (0, 0)),
                              size_w=1.0, size_h=con.FLEX, bgcolor=(123, 12, 12)),
                con.Container(page, PfObject(page, (0, 0), (0, 0)),
                              size_w=1.0, size_h=50,    bgcolor=(12, 12, 122)),
            ], align_h=con.ALIGN_STRETCH),
               size_w=1.0, size_h=con.FLEX, bgcolor=(122, 12, 12)), 
        ], padding=5), (0, 0), page.size))