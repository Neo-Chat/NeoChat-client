DEBUGGING = True                # отладка (выводит в консоль сообщения об ошибках)
DEBUGGING_REQUESTS_LOG = True   # добавляет все запросы и ответы в лог фаил

from PyForge.easel.platform import is_android, is_ios
from PyForge.font.ttf import Font
import configparser
import os

def saveConfig():
    with open(CONFIG_PATH, 'w', encoding="utf-8") as f:
        CONFIG.write(f)

NAME = "Neo Chat"

# FLET_APP_STORAGE_DATA - директория, куда приложению разрешено писать
# на Android/iOS/desktop. Локально (flet run) тоже работает и указывает
# на <project>/.flet/storage/data. Фолбэк на "." на случай, если
if (is_android() or is_ios()) or DEBUGGING:
    _APP_STORAGE = os.getenv("FLET_APP_STORAGE_DATA", ".")  # можно заменить на os.path.join(os.path.expanduser('~'), "NeoChat"), но на телефонах не будет работать
else:
    _APP_STORAGE = os.path.expanduser('~')

HOME = os.path.join(_APP_STORAGE, "NeoChat")  # путь к корневой папке
ROOT = '.'
LOG_PATH = os.path.join(HOME, "logs")
CONFIG_PATH = os.path.join(HOME, "config.ini")
LAN_PATH = os.path.join(HOME, "langes")  # путь к списку языков

if not os.path.isdir(HOME):         os.makedirs(HOME)
if not os.path.isdir(LAN_PATH):     os.makedirs(LAN_PATH)
if not os.path.isdir(LOG_PATH):     os.makedirs(LOG_PATH)
if not os.path.isfile(CONFIG_PATH):
    with open(CONFIG_PATH, 'w', encoding="utf-8") as f:
        f.write("""
[autologin]
is = 0
host =
port =

[WINDOW]
mode = 0

width = 1000
height = 700

[FONT]

text = NoticiaText-Regular.ttf
emoji = NotoColorEmoji.ttf
""")

THEME_MODS = [1, 2, 0]

CONFIG = configparser.ConfigParser()
CONFIG.read(CONFIG_PATH)  # раньше тут было "config.ini" - неверный относительный путь

PATH_FONT_TEXT = os.path.join("assets", "font", "NoticiaText-Regular.ttf")
PATH_FONT_EMOJI = os.path.join("assets", "font", "NoticiaText-Regular.ttf")

FONT_TEXT = Font(PATH_FONT_TEXT)
FONT_EMOJI = Font(PATH_FONT_EMOJI)

FONT_TEXT = Font()