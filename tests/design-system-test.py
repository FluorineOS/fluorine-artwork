#!/usr/bin/env python3
"""Static contracts for the FluorineOS artwork design system.

The icons are generated from tools/generate-icons.py; this test fails when the
committed SVGs, the icon theme index, or the toolkit theme files drift from the
documented rules. It needs no desktop session, package build, or network.

Run from the repository root:

    python3 tests/design-system-test.py
"""

from __future__ import annotations

import importlib.util
import json
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THEME = ROOT / "icons" / "Fluorine"
GENERATOR = ROOT / "tools" / "generate-icons.py"

APPROVED_COLORS = {"#E2E8F0", "#B4F03A"}
APPROVED_STROKES = {"1.5", "2"}
REQUIRED_ICONS = {
    # Shell and session controls.
    "actions/flr-ctl",
    "actions/flr-mode",
    "actions/flr-keys",
    "actions/flr-lock",
    # Default applications and the names their desktop entries ask for.
    "apps/flr-store",
    "apps/flr-settings",
    "apps/flr-sync",
    "apps/kitty",
    "apps/thunar",
    "apps/org.xfce.thunar",
    "apps/mousepad",
    "apps/org.xfce.mousepad",
    "apps/zathura",
    "apps/org.pwmt.zathura",
    "apps/mpv",
    "apps/swayimg",
    "apps/galculator",
    "apps/pavucontrol",
    "apps/multimedia-volume-control",
    "apps/file-roller",
    "apps/org.gnome.FileRoller",
    "apps/btop",
    "apps/utilities-system-monitor",
    "apps/blueman",
    "apps/blueman-device",
    "apps/wdisplays",
    "apps/network.cycles.wdisplays",
    "apps/help",
    "apps/org.gnome.Yelp",
    "apps/install-debian",
    "apps/calamares",
    "apps/drive-removable",
    "apps/org.xfce.volman",
    "apps/xarchiver",
    "apps/gvim",
    "apps/preferences-desktop-theme",
    "apps/preferences-desktop-theme-global",
    "places/folder",
    "places/home",
    "places/user-home",
    "places/user-desktop",
    "places/folder-download",
    "places/folder-music",
    "places/folder-pictures",
    "places/folder-publicshare",
    "places/folder-templates",
    "places/folder-videos",
    "places/computer",
    "places/drive-harddisk",
    "places/network-workgroup",
    "places/user-trash",
    "places/user-trash-full",
    "apps/browser",
    "apps/web-browser",
    "apps/system-file-manager",
    "apps/utilities-terminal",
    "apps/image-viewer",
    "apps/multimedia-player",
    # Settings sidebar rows that used to fall back to Adwaita.
    "actions/input-keyboard",
    "actions/preferences-desktop-accessibility",
    "status/preferences-system-notifications",
}

failures: list[str] = []
checks = 0


def check(condition: bool, message: str) -> None:
    global checks
    checks += 1
    if not condition:
        failures.append(message)


def parse_attributes(text: str) -> dict[str, str]:
    attrs: dict[str, str] = {}
    for key, value in re.findall(r'([a-zA-Z:-]+)="([^"]*)"', text):
        attrs[key] = value
    return attrs


def check_committed_icons_match_generator() -> None:
    spec = importlib.util.spec_from_file_location("fluorine_icons", GENERATOR)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)

    with tempfile.TemporaryDirectory() as tmp:
        module.THEME = Path(tmp) / "Fluorine"
        module.main()
        generated = {
            path.relative_to(module.THEME): path.read_bytes()
            for path in module.THEME.rglob("*.svg")
        }

    committed = {
        path.relative_to(THEME): path.read_bytes() for path in THEME.rglob("*.svg")
    }
    missing = sorted(str(name) for name in generated.keys() - committed.keys())
    stale = sorted(str(name) for name in generated.keys() & committed.keys()
                   if generated[name] != committed[name])
    extra = sorted(str(name) for name in committed.keys() - generated.keys())
    check(not missing, "generator output is missing from the tree: " + ", ".join(missing))
    check(not stale, "committed icons differ from the generator: " + ", ".join(stale))
    check(not extra, "committed icons have no generator source: " + ", ".join(extra))


def check_geometry() -> None:
    for path in sorted(THEME.rglob("*.svg")):
        rel = path.relative_to(THEME)
        text = path.read_text()
        attrs = parse_attributes(text.split(">", 1)[0])
        check(attrs.get("viewBox") == "0 0 24 24", f"{rel}: viewBox is not 24x24")
        check(attrs.get("width") == "24" and attrs.get("height") == "24",
              f"{rel}: intrinsic size is not 24x24")

        strokes = set(re.findall(r'stroke-width="([^"]+)"', text))
        check(strokes <= APPROVED_STROKES,
              f"{rel}: unapproved stroke width(s) {sorted(strokes - APPROVED_STROKES)}")

        colors = {value.upper() for value in re.findall(r'#[0-9A-Fa-f]{6}', text)}
        check(colors <= APPROVED_COLORS,
              f"{rel}: unapproved colour(s) {sorted(colors - APPROVED_COLORS)}")

        if rel.name.endswith("-symbolic.svg"):
            check("currentColor" in text, f"{rel}: symbolic icon does not use currentColor")
            check(not colors, f"{rel}: symbolic icon hardcodes a colour")

        if rel.parent.name == "status":
            check("#B4F03A" not in text.upper(),
                  f"{rel}: status glyph must stay monochrome so the accent marks state")


def check_required_names() -> None:
    for name in sorted(REQUIRED_ICONS):
        for suffix in ("", "-symbolic"):
            check((THEME / "scalable" / f"{name}{suffix}.svg").is_file(),
                  f"required icon missing: {name}{suffix}.svg")


def check_application_icon_independence() -> None:
    # Application identities must not be overwritten by the smaller shell
    # glyph that happens to share their name. The launcher renders app icons at
    # a larger optical size than the Waybar status cluster.
    for app_icon, shell_glyph in (
        ("apps/blueman", "status/flr-bluetooth"),
        ("apps/wdisplays", "actions/flr-display"),
    ):
        app_text = (THEME / "scalable" / f"{app_icon}.svg").read_text()
        glyph_text = (THEME / "scalable" / f"{shell_glyph}.svg").read_text()
        check(app_text != glyph_text,
              f"application icon {app_icon} was replaced by shell glyph {shell_glyph}")


def check_index() -> None:
    index = (THEME / "index.theme").read_text()
    check("Inherits=Adwaita,hicolor" in index, "icon theme must inherit Adwaita,hicolor")
    for directory in ("scalable/actions", "scalable/apps", "scalable/status"):
        check(directory in index, f"index.theme is missing {directory}")


def check_tokens() -> None:
    tokens = json.loads((ROOT / "theme" / "tokens.json").read_text())
    css = (ROOT / "theme" / "tokens.css").read_text()

    for group in ("color", "geometry", "type", "motion"):
        check(group in tokens, f"tokens.json: {group} group is missing")

    for name, value in tokens["color"].items():
        check(f"@define-color flr_{name} {value};" in css,
              f"tokens.css: flr_{name} does not match tokens.json")

    # The compositor, launcher, lock screen, terminal, and Qt palette cannot
    # import CSS. Their literals are compared against the manifest by the
    # desktop contract; this side only proves the manifest is complete.
    required = {"canvas", "carbon", "hairline", "accent", "accent_ink", "moss",
                "text", "muted", "success", "warning", "error"}
    check(required <= set(tokens["color"]),
          "tokens.json: colour roles are incomplete")
    check(tokens["geometry"]["focus_ring_px"] == 2,
          "tokens.json: focus ring is not 2px")
    check(tokens["motion"]["hover_ms"] < tokens["motion"]["surface_ms"] <
          tokens["motion"]["window_ms"],
          "tokens.json: motion durations are not ordered fast to slow")


def check_toolkit_theme() -> None:
    for version in ("gtk-3.0", "gtk-4.0"):
        css = (ROOT / "skel" / ".config" / version / "gtk.css").read_text()
        check("border-radius: 0;" in css, f"GTK {version}: corners are not square")
        check('@import url("../fluorine/tokens.css");' in css,
              f"GTK {version}: shared tokens are not imported")
        check("@define-color accent_color @flr_accent;" in css,
              f"GTK {version}: accent token is missing")
        raw = sorted(set(re.findall(r"#[0-9a-fA-F]{6}", css)))
        check(not raw, f"GTK {version}: surface colours bypass the token layer: {raw}")
        check("outline: 2px solid @flr_accent;" in css and
              "outline-offset: 2px;" in css,
              f"GTK {version}: keyboard focus ring is not 2px")
        settings = (ROOT / "skel" / ".config" / version / "settings.ini").read_text()
        check("gtk-icon-theme-name=Fluorine" in settings,
              f"GTK {version}: icon theme is not Fluorine")
        check("gtk-font-name=Space Grotesk 11" in settings,
              f"GTK {version}: base font is not 11pt")
        check("gtk-enable-animations=true" in settings,
              f"GTK {version}: the motion default is not explicit")
        theme_name = "gtk-theme-name=Adwaita-dark" if version == "gtk-3.0" else "gtk-theme-name=Adwaita"
        check(theme_name in settings,
              f"GTK {version}: dark Adwaita variant is not selected")

    for version in ("qt5ct", "qt6ct"):
        conf = (ROOT / "skel" / ".config" / version / f"{version}.conf").read_text()
        check("icon_theme=Fluorine" in conf, f"{version}: icon theme is not Fluorine")
        check("style=Fusion" in conf, f"{version}: widget style is not Fusion")
        check("menus_have_icons=false" in conf,
              f"{version}: menu icons disagree with GTK")


def main() -> int:
    check_committed_icons_match_generator()
    check_geometry()
    check_required_names()
    check_application_icon_independence()
    check_index()
    check_tokens()
    check_toolkit_theme()

    if failures:
        for failure in failures:
            print(f"FAIL {failure}")
        print(f"\n{checks - len(failures)} passed, {len(failures)} failed")
        return 1

    print(f"{checks} design-system contracts passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
