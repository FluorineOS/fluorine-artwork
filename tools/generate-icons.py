#!/usr/bin/env python3
"""Generate the Fluorine geometric icon theme.

Every icon is drawn on a 24x24 grid with square caps and mitred joins. Primary
geometry uses a 1.5px #E2E8F0 stroke; the single active detail uses a 2px
#B4F03A stroke or fill. The -symbolic variants replace both colors with
currentColor so GTK, Waybar, and other toolkit surfaces can recolor them.

Panel glyphs (the status group, flr-mode, and flr-ctl) are deliberately
monochrome. Waybar paints them at 16px inside every bar module, so a lime
detail on each one would put the accent on eight glyphs at once. The accent in
the shell is reserved for state: the active workspace, focus, and the
notification dot.

Application icons keep one lime detail because they are identity marks in the
launcher and the icon theme. Missing launcher icons are not invented from
another family: they are drawn here on the same grid and stroke weights.

Run from the repository root:

    python3 tools/generate-icons.py
"""

from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent.parent
THEME = ROOT / "icons" / "Fluorine"
COLORS = {"primary": "#E2E8F0", "accent": "#B4F03A"}
GRID = 24


def el(tag, tone, stroke_width=None, **attrs):
    return {"tag": tag, "tone": tone, "width": stroke_width, "attrs": attrs}


def rect(tone, x, y, width, height, stroke=None):
    return el("rect", tone, stroke, x=x, y=y, width=width, height=height)


def line(tone, x1, y1, x2, y2, stroke=None):
    return el("line", tone, stroke, x1=x1, y1=y1, x2=x2, y2=y2)


def path(tone, d, stroke=None):
    return el("path", tone, stroke, d=d)


def polyline(tone, points, stroke=None):
    return el("polyline", tone, stroke, points=points)


def polygon(tone, points, stroke=None):
    return el("polygon", tone, stroke, points=points)


def circle(tone, cx, cy, r, stroke=None):
    return el("circle", tone, stroke, cx=cx, cy=cy, r=r)


ICONS = {
    # System control: a 2x2 control matrix. The active cell is a solid
    # foreground block rather than a lime outline, because the bar already
    # carries this glyph at 16px and must not repeat the accent eight times.
    "flr-ctl": (
        "actions",
        [
            rect("primary", 3.5, 3.5, 7, 7, 1.5),
            rect("primary", 13.5, 3.5, 7, 7, 1.5),
            rect("primary", 3.5, 13.5, 7, 7, 1.5),
            rect("fill-primary", 13.5, 13.5, 7, 7),
        ],
    ),
    # Workstation mode: one display split into a resting and an active pane.
    "flr-mode": (
        "actions",
        [
            rect("primary", 3.5, 4.5, 17, 12, 1.5),
            line("primary", 12, 16.5, 12, 20.5, 1.5),
            line("primary", 8, 20.5, 16, 20.5, 1.5),
            line("primary", 12, 4.5, 12, 16.5, 1.5),
        ],
    ),
    # Application hub: three tiles and one lime add affordance. Distinct from
    # flr-ctl so the Store no longer borrows the system-menu glyph.
    "flr-store": (
        "apps",
        [
            rect("primary", 3.5, 3.5, 7, 7, 1.5),
            rect("primary", 13.5, 3.5, 7, 7, 1.5),
            rect("primary", 3.5, 13.5, 7, 7, 1.5),
            line("accent", 17, 14.5, 17, 20.5, 2),
            line("accent", 14, 17.5, 20, 17.5, 2),
        ],
    ),
    # Development category: a code bracket pair and one lime slash.
    "flr-dev": (
        "actions",
        [
            polyline("primary", "8.5,7 4,12 8.5,17", 1.5),
            polyline("primary", "15.5,7 20,12 15.5,17", 1.5),
            line("accent", 13.5, 6.5, 10.5, 17.5, 2),
        ],
    ),
    # Snapshot manager: a timeline with a selected snapshot marker.
    "flr-snapshot": (
        "actions",
        [
            line("primary", 6.5, 3.5, 6.5, 20.5, 1.5),
            line("primary", 6.5, 6.5, 10.5, 6.5, 1.5),
            line("primary", 6.5, 12, 10.5, 12, 1.5),
            line("primary", 6.5, 17.5, 10.5, 17.5, 1.5),
            rect("accent", 12, 9, 6, 6, 2),
        ],
    ),
    # Shader toggle: a prism crossed by one lime beam.
    "flr-shader": (
        "actions",
        [
            path("primary", "M12 3.5 L20.5 20.5 L3.5 20.5 Z", 1.5),
            line("accent", 4.5, 13.5, 19.5, 13.5, 2),
        ],
    ),
    # Wallpaper switcher: a framed horizon with a lime sun.
    "flr-wall": (
        "actions",
        [
            rect("primary", 3.5, 4.5, 17, 15, 1.5),
            polyline("primary", "6.5,16.5 10,12.5 13,15 15.5,10.5 19.5,16.5", 1.5),
            rect("fill-accent", 16.5, 6.5, 2.5, 2.5),
        ],
    ),
    # Terminal: a prompt chevron and a resting cursor line.
    "kitty": (
        "apps",
        [
            rect("primary", 3.5, 4.5, 17, 15, 1.5),
            polyline("accent", "7.5,9.5 10.5,12.5 7.5,15.5", 2),
            line("primary", 13, 15.5, 17, 15.5, 1.5),
        ],
    ),
    # File manager: a folder with a lime tab.
    "thunar": (
        "apps",
        [
            path("primary", "M3.5 8.5 H9.5 L11.5 10.5 H20.5 V19.5 H3.5 Z", 1.5),
            path("accent", "M3.5 8.5 H9.5 L11.5 10.5", 2),
        ],
    ),
    # Browser: a meridian globe with a lime equator.
    "browser": (
        "apps",
        [
            circle("primary", 12, 12, 8.5, 1.5),
            path("primary", "M12 3.5 C8.5 7.5 8.5 16.5 12 20.5", 1.5),
            path("primary", "M12 3.5 C15.5 7.5 15.5 16.5 12 20.5", 1.5),
            line("accent", 3.5, 12, 20.5, 12, 2),
        ],
    ),
    # Settings: three sliders with the selected control in lime.
    "flr-settings": (
        "apps",
        [
            line("primary", 3.5, 7, 20.5, 7, 1.5),
            line("primary", 3.5, 12, 20.5, 12, 1.5),
            line("primary", 3.5, 17, 20.5, 17, 1.5),
            rect("primary", 14, 5.5, 3, 3, 1.5),
            rect("accent", 7, 10.5, 3, 3, 2),
            rect("primary", 15, 15.5, 3, 3, 1.5),
        ],
    ),
    # Sync: two circulation arrows, the return path in lime.
    "flr-sync": (
        "apps",
        [
            path("primary", "M4.5 12 a7.5 7.5 0 0 1 12.8-5.3", 1.5),
            polyline("accent", "17.5,3.5 17.5,8 13,8", 2),
            path("primary", "M19.5 12 a7.5 7.5 0 0 1-12.8 5.3", 1.5),
            polyline("accent", "6.5,20.5 6.5,16 11,16", 2),
        ],
    ),
    # System doctor: a shield with a lime medical cross.
    "flr-doctor": (
        "apps",
        [
            path("primary", "M4.5 3.5 H19.5 V14.5 L12 20.5 L4.5 14.5 Z", 1.5),
            line("accent", 12, 7, 12, 15, 2),
            line("accent", 8, 11, 16, 11, 2),
        ],
    ),
    # Power profile: the standard power ring. Panel glyphs stay monochrome.
    "flr-power": (
        "status",
        [
            path("primary", "M7.8 6.3 A7 7 0 1 0 16.2 6.3", 1.5),
            line("primary", 12, 3.5, 12, 10.5, 1.5),
        ],
    ),
    # Network: three ascending signal bars.
    "flr-network": (
        "status",
        [
            line("primary", 3.5, 20.5, 20.5, 20.5, 1.5),
            line("primary", 5.5, 20.5, 5.5, 16.5, 1.5),
            line("primary", 11.5, 20.5, 11.5, 11.5, 1.5),
            line("primary", 17.5, 20.5, 17.5, 6.5, 1.5),
        ],
    ),
    # Bluetooth: the rune with a solid center node.
    "flr-bluetooth": (
        "status",
        [
            line("primary", 12, 3.5, 12, 20.5, 1.5),
            polyline("primary", "12,3.5 18,8.5 6,16.5", 1.5),
            polyline("primary", "12,20.5 18,15.5 6,7.5", 1.5),
            rect("fill-primary", 10.5, 10.5, 3, 3),
        ],
    ),
    # Audio: a speaker with one output arc.
    "flr-audio": (
        "status",
        [
            polygon("primary", "4.5,9.5 8.5,9.5 13.5,5.5 13.5,18.5 8.5,14.5 4.5,14.5", 1.5),
            path("primary", "M16 9 A4.5 4.5 0 0 1 16 15", 1.5),
        ],
    ),
    # Battery: an outlined cell with a solid charge level.
    "flr-battery": (
        "status",
        [
            rect("primary", 3.5, 7.5, 15, 9, 1.5),
            rect("primary", 19, 10.5, 2, 3, 1.5),
            rect("fill-primary", 6, 10, 7, 4),
        ],
    ),
    # Display layout: one monitor with a lime scan line.
    "flr-display": (
        "actions",
        [
            rect("primary", 3.5, 4.5, 17, 12, 1.5),
            line("primary", 12, 16.5, 12, 20.5, 1.5),
            line("primary", 8, 20.5, 16, 20.5, 1.5),
            line("accent", 6.5, 10.5, 17.5, 10.5, 2),
        ],
    ),
    # Keybindings: a keyboard with a lime space bar.
    "flr-keys": (
        "actions",
        [
            rect("primary", 2.5, 6.5, 19, 11, 1.5),
            line("primary", 6, 9.5, 6, 11.5, 1.5),
            line("primary", 9.5, 9.5, 9.5, 11.5, 1.5),
            line("primary", 13, 9.5, 13, 11.5, 1.5),
            line("primary", 16.5, 9.5, 16.5, 11.5, 1.5),
            line("accent", 8, 14.5, 16, 14.5, 2),
        ],
    ),
    # Lock: a padlock with a lime keyhole.
    "flr-lock": (
        "actions",
        [
            path("primary", "M8.5 10.5 V8.5 A3.5 3.5 0 0 1 15.5 8.5 V10.5", 1.5),
            rect("primary", 5.5, 10.5, 13, 9.5, 1.5),
            circle("fill-accent", 12, 14.5, 1.5),
            line("accent", 12, 16, 12, 17.5, 2),
        ],
    ),
    # Suspend: a pause symbol with a lime base rule.
    "flr-suspend": (
        "actions",
        [
            rect("primary", 7.5, 5.5, 3, 13, 1.5),
            rect("primary", 13.5, 5.5, 3, 13, 1.5),
            line("accent", 7.5, 20.5, 16.5, 20.5, 2),
        ],
    ),
    # Reboot: a circular arrow with a lime head.
    "flr-reboot": (
        "actions",
        [
            path("primary", "M18.5 7.5 A7.5 7.5 0 1 1 12 4.5", 1.5),
            polyline("accent", "15.5,6.5 18.5,7.5 17.5,10.5", 2),
        ],
    ),
    # Shut down: a door with a lime exit arrow.
    "flr-poweroff": (
        "actions",
        [
            rect("primary", 5.5, 3.5, 13, 17, 1.5),
            line("accent", 10, 12, 19, 12, 2),
            polyline("accent", "16,9 19,12 16,15", 2),
        ],
    ),
    # System monitor: axes with a lime trend line.
    "flr-monitor": (
        "actions",
        [
            line("primary", 4.5, 3.5, 4.5, 20.5, 1.5),
            line("primary", 4.5, 20.5, 20.5, 20.5, 1.5),
            polyline("accent", "7,16 10,12 13,14 17,7", 2),
        ],
    ),
    # Clock: a dial with two hands and a solid hub.
    "flr-clock": (
        "status",
        [
            circle("primary", 12, 12, 8.5, 1.5),
            line("primary", 12, 12, 12, 7, 1.5),
            line("primary", 12, 12, 16.5, 12, 1.5),
            circle("fill-primary", 12, 12, 1),
        ],
    ),
    # Update: a download arrow above a tray.
    "flr-update": (
        "actions",
        [
            path("primary", "M4.5 15.5 V20.5 H19.5 V15.5", 1.5),
            line("accent", 12, 3.5, 12, 14.5, 2),
            polyline("accent", "8.5,11 12,14.5 15.5,11", 2),
        ],
    ),
    # Text editor: a page with a folded corner and the active line in lime.
    "mousepad": (
        "apps",
        [
            path("primary", "M6.5 3.5 H15 L19 7.5 V20.5 H6.5 Z", 1.5),
            polyline("primary", "14.5,3.5 14.5,8 19,8", 1.5),
            line("primary", 9, 11.5, 16, 11.5, 1.5),
            line("primary", 9, 15, 16, 15, 1.5),
            line("accent", 9, 18.5, 14, 18.5, 2),
        ],
    ),
    # Document viewer: an open book with the reading line in lime.
    "zathura": (
        "apps",
        [
            path("primary", "M12 5.5 C9.5 3.8 6.5 3.5 3.5 4.5 V19.5 C6.5 18.5 9.5 18.8 12 20.5 C14.5 18.8 17.5 18.5 20.5 19.5 V4.5 C17.5 3.5 14.5 3.8 12 5.5 Z", 1.5),
            line("primary", 12, 5.5, 12, 20.5, 1.5),
            line("accent", 5.5, 11.5, 9.5, 11.5, 2),
            line("primary", 14.5, 11.5, 18.5, 11.5, 1.5),
        ],
    ),
    # Media player: a screen with a solid play mark.
    "mpv": (
        "apps",
        [
            rect("primary", 3.5, 4.5, 17, 15, 1.5),
            polygon("fill-accent", "10,8.5 16,12 10,15.5"),
        ],
    ),
    # Image viewer: a framed photograph with a lime sun.
    "swayimg": (
        "apps",
        [
            rect("primary", 3.5, 4.5, 17, 15, 1.5),
            polyline("primary", "6.5,16 10,12.5 13,15 15.5,11 19.5,16", 1.5),
            circle("fill-accent", 16.5, 8, 1.4),
        ],
    ),
    # Calculator: a keypad with the display value in lime.
    "galculator": (
        "apps",
        [
            rect("primary", 5.5, 3.5, 13, 17, 1.5),
            rect("primary", 8, 6.5, 8, 3, 1.5),
            line("accent", 9.5, 8, 14.5, 8, 2),
            line("primary", 8.5, 13.5, 15.5, 13.5, 1.5),
            line("primary", 8.5, 17, 15.5, 17, 1.5),
        ],
    ),
    # Audio mixer: three faders with the middle track in lime.
    "pavucontrol": (
        "apps",
        [
            line("primary", 5.5, 3.5, 5.5, 20.5, 1.5),
            line("primary", 12, 3.5, 12, 20.5, 1.5),
            line("primary", 18.5, 3.5, 18.5, 20.5, 1.5),
            rect("primary", 4, 8, 3, 3, 1.5),
            rect("accent", 10.5, 12.5, 3, 3, 2),
            rect("primary", 17, 6, 3, 3, 1.5),
        ],
    ),
    # Archive manager: a box with the zip seam in lime.
    "file-roller": (
        "apps",
        [
            rect("primary", 4.5, 7.5, 15, 13, 1.5),
            line("primary", 3.5, 7.5, 20.5, 7.5, 1.5),
            path("primary", "M9.5 7.5 V4.5 H14.5 V7.5", 1.5),
            line("accent", 12, 9.5, 12, 14.5, 2),
        ],
    ),
    # System monitor: a terminal with three live bars in lime.
    "btop": (
        "apps",
        [
            rect("primary", 3.5, 4.5, 17, 12, 1.5),
            line("primary", 12, 16.5, 12, 20.5, 1.5),
            line("primary", 8, 20.5, 16, 20.5, 1.5),
            line("accent", 7, 13.5, 7, 10.5, 2),
            line("accent", 12, 13.5, 12, 8, 2),
            line("accent", 17, 13.5, 17, 11.5, 2),
        ],
    ),
    # Bluetooth: the rune with one lime link detail for application surfaces.
    "blueman": (
        "apps",
        [
            line("primary", 12, 3.5, 12, 20.5, 1.5),
            polyline("primary", "12,3.5 18,8.5 6,16.5", 1.5),
            polyline("primary", "12,20.5 18,15.5 6,7.5", 1.5),
            rect("accent", 10.5, 10.5, 3, 3),
        ],
    ),
    # Display layout: two panes with the active pane in lime.
    "wdisplays": (
        "apps",
        [
            rect("primary", 3.5, 4.5, 17, 12, 1.5),
            line("primary", 12, 4.5, 12, 16.5, 1.5),
            rect("fill-accent", 14, 9, 4, 4),
            line("primary", 12, 16.5, 12, 20.5, 1.5),
            line("primary", 8, 20.5, 16, 20.5, 1.5),
        ],
    ),
    # Help: a question mark with one lime terminal dot.
    "help": (
        "apps",
        [
            path("primary", "M8.5 9 C8.5 5.5 15.5 5.5 15.5 9.5 C15.5 12 12 12.5 12 15", 1.5),
            rect("accent", 10.8, 17, 2.4, 2.4),
        ],
    ),
    # Installer: a download arrow entering a drive tray.
    "install-debian": (
        "apps",
        [
            rect("primary", 3.5, 14.5, 17, 6, 1.5),
            line("primary", 12, 4.5, 12, 12.5, 1.5),
            polyline("accent", "8.5,9 12,12.5 15.5,9", 2),
            line("primary", 6.5, 17.5, 17.5, 17.5, 1.5),
        ],
    ),
    # Removable media: a drive with one lime activity slot.
    "drive-removable": (
        "apps",
        [
            rect("primary", 3.5, 7.5, 17, 9, 1.5),
            line("primary", 6, 16.5, 6, 19.5, 1.5),
            line("primary", 18, 16.5, 18, 19.5, 1.5),
            line("accent", 7, 12, 17, 12, 2),
        ],
    ),
    # Places: one folder silhouette with a lime tab. Thunar and GTK file
    # choosers resolve most of their sidebar and content icons through the
    # places context, so these names must exist to avoid Adwaita's blue set.
    "folder": (
        "places",
        [
            path("primary", "M3.5 7 H9.5 L11.5 9 H20.5 V18.5 H3.5 Z", 1.5),
            line("accent", 3.5, 7, 9.5, 7, 2),
        ],
    ),
    # Home: a square house with a lime door.
    "home": (
        "places",
        [
            path("primary", "M4.5 11 L12 4 L19.5 11 V19.5 H4.5 Z", 1.5),
            rect("accent", 10.5, 14.5, 3, 5),
        ],
    ),
    # Trash: a square can with a lime lid line.
    "user-trash": (
        "places",
        [
            path("primary", "M5.5 6.5 H18.5 L17.5 20.5 H6.5 Z", 1.5),
            line("accent", 3.5, 6.5, 20.5, 6.5, 2),
            line("primary", 9, 3.5, 15, 3.5, 1.5),
        ],
    ),
    # Network: a globe with one lime latitude.
    "network-workgroup": (
        "places",
        [
            circle("primary", 12, 12, 8.5, 1.5),
            line("primary", 12, 3.5, 12, 20.5, 1.5),
            path("primary", "M5 8.5 C8 10 16 10 19 8.5", 1.5),
            line("accent", 4.5, 15, 19.5, 15, 2),
        ],
    ),
    # Drive: a hard-disk slab with a lime activity slot.
    "drive-harddisk": (
        "places",
        [
            rect("primary", 3.5, 6.5, 17, 11, 1.5),
            line("accent", 6.5, 12, 17.5, 12, 2),
            line("primary", 6.5, 15, 6.5, 15.01, 2),
        ],
    ),
    # Accessibility: a person with open arms. Used as a symbolic row glyph.
    "accessibility": (
        "actions",
        [
            circle("primary", 12, 5.5, 2, 1.5),
            line("primary", 4.5, 9.5, 19.5, 9.5, 1.5),
            line("primary", 12, 9.5, 12, 14.5, 1.5),
            polyline("primary", "8,20.5 12,14.5 16,20.5", 1.5),
        ],
    ),
    # Notifications: a bell. Monochrome so the bar dot carries the accent.
    "notifications": (
        "status",
        [
            path("primary", "M6.5 17.5 H17.5 L15.8 15.2 V10.8 A3.8 3.8 0 0 0 8.2 10.8 V15.2 Z", 1.5),
            line("primary", 10.5, 20.5, 13.5, 20.5, 1.5),
        ],
    ),
}


INDEX_THEME = """[Icon Theme]
Name=Fluorine
Comment=Geometric system icons for FluorineOS
Inherits=Adwaita,hicolor
Example=flr-ctl
Directories=scalable/actions,scalable/apps,scalable/places,scalable/status

[scalable/actions]
Context=Actions
Size=24
MinSize=16
MaxSize=512
Type=Scalable

[scalable/apps]
Context=Applications
Size=24
MinSize=16
MaxSize=512
Type=Scalable

[scalable/places]
Context=Places
Size=24
MinSize=16
MaxSize=512
Type=Scalable

[scalable/status]
Context=Status
Size=24
MinSize=16
MaxSize=512
Type=Scalable
"""


def fmt(value):
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def render(elements, symbolic):
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" '
        'viewBox="0 0 24 24">',
        '  <g fill="none" stroke-linecap="square" stroke-linejoin="miter">',
    ]

    for element in elements:
        tag = element["tag"]
        tone = element["tone"]
        attrs = " ".join(
            '{}="{}"'.format(key, fmt(value))
            for key, value in element["attrs"].items()
        )

        if tone.startswith("fill-"):
            color = "currentColor" if symbolic else COLORS[tone[5:]]
            lines.append(
                '    <{} {} fill="{}" stroke="none"/>'.format(tag, attrs, color)
            )
        else:
            color = "currentColor" if symbolic else COLORS[tone]
            width = element["width"] if element["width"] is not None else 1.5
            lines.append(
                '    <{} {} stroke="{}" stroke-width="{}"/>'.format(
                    tag, attrs, color, fmt(width)
                )
            )

    lines.extend(["  </g>", "</svg>", ""])
    return "\n".join(lines)


def write_icon(name, directory, elements):
    for suffix, symbolic in (("", False), ("-symbolic", True)):
        target = THEME / "scalable" / directory / (name + suffix + ".svg")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render(elements, symbolic), encoding="ascii", newline="\n")


def write_aliases():
    """Publish the names third-party desktop entries ask for.

    Debian ships several names per application (upstream reverse-DNS and a
    generic role name). Copying the Fluorine artwork to each name keeps the
    launcher inside one icon family instead of falling back to Adwaita for a
    spelling the theme does not know. Each full-colour alias copies its
    symbolic counterpart too.
    """
    aliases = {
        # Applications already installed by the default package set.
        "apps/org.xfce.thunar.svg": "apps/thunar.svg",
        "apps/system-file-manager.svg": "apps/thunar.svg",
        "apps/org.xfce.mousepad.svg": "apps/mousepad.svg",
        "apps/org.pwmt.zathura.svg": "apps/zathura.svg",
        "apps/org.gnome.FileRoller.svg": "apps/file-roller.svg",
        "apps/utilities-system-monitor.svg": "apps/btop.svg",
        "apps/multimedia-volume-control.svg": "apps/pavucontrol.svg",
        "apps/utilities-terminal.svg": "apps/kitty.svg",
        "apps/accessories-calculator.svg": "apps/galculator.svg",
        "apps/image-viewer.svg": "apps/swayimg.svg",
        "apps/multimedia-player.svg": "apps/mpv.svg",
        "apps/blueman-device.svg": "apps/blueman.svg",
        "apps/network.cycles.wdisplays.svg": "apps/wdisplays.svg",
        "apps/xarchiver.svg": "apps/file-roller.svg",
        "apps/gvim.svg": "apps/mousepad.svg",
        "apps/preferences-desktop-theme.svg": "apps/flr-settings.svg",
        "apps/preferences-desktop-theme-global.svg": "apps/flr-settings.svg",
        "apps/org.xfce.volman.svg": "apps/drive-removable.svg",
        "apps/org.gnome.Yelp.svg": "apps/help.svg",
        "apps/calamares.svg": "apps/install-debian.svg",
        # Generic role names that toolkits look up for their own surfaces.
        "apps/preferences-system.svg": "apps/flr-settings.svg",
        "apps/preferences-desktop.svg": "apps/flr-settings.svg",
        "apps/web-browser.svg": "apps/browser.svg",
        # Settings-sidebar names that previously fell back to Adwaita.
        "actions/input-keyboard.svg": "actions/flr-keys.svg",
        "actions/preferences-desktop-accessibility.svg": "actions/accessibility.svg",
        "status/preferences-system-notifications.svg": "status/notifications.svg",
        # Places names used by Thunar's sidebar, content view, and file choosers.
        "places/user-home.svg": "places/home.svg",
        "places/user-desktop.svg": "places/folder.svg",
        "places/folder-documents.svg": "places/folder.svg",
        "places/folder-download.svg": "places/folder.svg",
        "places/folder-downloads.svg": "places/folder.svg",
        "places/folder-music.svg": "places/folder.svg",
        "places/folder-pictures.svg": "places/folder.svg",
        "places/folder-publicshare.svg": "places/folder.svg",
        "places/folder-templates.svg": "places/folder.svg",
        "places/folder-videos.svg": "places/folder.svg",
        "places/computer.svg": "places/drive-harddisk.svg",
        "places/user-trash-full.svg": "places/user-trash.svg",
    }
    for destination, source in aliases.items():
        source_path = THEME / "scalable" / source
        destination_path = THEME / "scalable" / destination
        symbolic_destination = destination_path.with_name(
            destination_path.stem + "-symbolic.svg"
        )
        symbolic_source = source_path.with_name(source_path.stem + "-symbolic.svg")
        shutil.copyfile(source_path, destination_path)
        shutil.copyfile(symbolic_source, symbolic_destination)


def main():
    for directory in ("actions", "apps", "places", "status"):
        (THEME / "scalable" / directory).mkdir(parents=True, exist_ok=True)

    for name, (directory, elements) in ICONS.items():
        write_icon(name, directory, elements)

    write_aliases()
    (THEME / "index.theme").write_text(INDEX_THEME, encoding="ascii", newline="\n")
    print("wrote {} icons to {}".format(len(ICONS) * 2, THEME))


if __name__ == "__main__":
    main()
