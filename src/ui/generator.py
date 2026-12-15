# для генерации текстур и стилей

from PyForge.easel.surface import Surface
from PyForge.easel.draw import rect
from PyForge.pfmath.rect import Rect

import sdl2, os

def LoadSVG(file: str) -> Surface:
    rwops = sdl2.SDL_RWFromFile(file.encode(), b"rb")
    if not rwops:
        print("Не удалось открыть файл:", sdl2.SDL_GetError())
        return Surface((0, 0))
    else:
        surface = Surface(sdl2.sdlimage.IMG_LoadSVG_RW(rwops))
        sdl2.SDL_RWclose(rwops)
        return surface

def genStrokePanel(wh: tuple[int, int], colorfom = (0xFF, 0xFF, 0xFF, 0), colorStroke = (160, 202, 253), width=2, border_radius=10):
    sur = Surface(wh)
    sur.fill(colorfom)
    rect(sur, colorStroke, (0, 0, *wh), border_radius=border_radius, width=width)
    return sur