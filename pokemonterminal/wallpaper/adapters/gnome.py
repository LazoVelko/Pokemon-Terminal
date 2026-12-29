from os import environ
from subprocess import run

from . import WallpaperProvider as _WProv


class GnomeProvider(_WProv):
    __session_names = ["gnome", "ubuntu"]

    def change_wallpaper(path: str):
        schema = "org.gnome.desktop.background"
        keys = run(["gsettings", "list-keys", schema], check=True, capture_output=True, text=True).stdout.splitlines()
        for key in ("picture-uri", "picture-uri-dark"):
            if key in keys:
                run(["gsettings", "set", schema, key, f"file://{path}"], check=True)

    def is_compatible() -> bool:
        return environ.get("DESKTOP_SESSION", default='').lower() in GnomeProvider.__session_names

    def __str__():
        return "GNOME Shell Desktop"
