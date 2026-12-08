from PyForge.easel.app import App, WINDOW_RESIZABLE
from PyForge.easel.scene import Scene
from PyForge.easel.surface import Surface
from PyForge.widget.button import Button
from .ui.server import ServerMenu

def main(dir: str) -> int:
    app = App(size=(400, 400), scene=[ServerMenu], color=(25,25,25), flags=WINDOW_RESIZABLE)
    app.start()