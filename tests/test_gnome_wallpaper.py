from types import SimpleNamespace
from unittest.mock import patch

from pokemonterminal.wallpaper.adapters.gnome import GnomeProvider


def test_sets_both_light_and_dark_wallpapers():
    with patch("pokemonterminal.wallpaper.adapters.gnome.run") as run:
        run.return_value = SimpleNamespace(stdout="picture-uri\npicture-uri-dark\n")
        GnomeProvider.change_wallpaper("/tmp/wallpaper.png")
    assert [call.args[0][3] for call in run.call_args_list[1:]] == ["picture-uri", "picture-uri-dark"]


def test_supports_gnome_without_dark_key():
    with patch("pokemonterminal.wallpaper.adapters.gnome.run") as run:
        run.return_value = SimpleNamespace(stdout="picture-uri\n")
        GnomeProvider.change_wallpaper("/tmp/wallpaper.png")
    assert [call.args[0][3] for call in run.call_args_list[1:]] == ["picture-uri"]
