# fluorine-artwork

`Debian 13 Trixie | Hyprland 0.55+ | x86_64`

> Looking for the FluorineOS ISO? Official images are published in the
> [FluorineOS/fluorine repository](https://github.com/FluorineOS/fluorine/releases/latest).

`fluorine-artwork` installs AMOLED wallpapers, the Plymouth and GRUB themes, icon assets,
Calamares branding, and GTK, Qt, and gsettings defaults.

## Package Contents

| Installed path | Description |
| --- | --- |
| `/usr/share/backgrounds/fluorineos/` | 3840x2160 SVG wallpapers |
| `/usr/share/backgrounds/fluorine/` | 3840x2160 PNG wallpapers |
| `/usr/share/icons/Fluorine/` | Fluorine 24px icon theme, including default-application and panel glyphs |
| `/usr/share/plymouth/themes/fluorine/` | Plymouth boot splash |
| `/usr/share/grub/themes/fluorine/` | GRUB2 boot menu theme |
| `/usr/share/fastfetch/` | fastfetch configuration and logo |
| `/usr/share/fluorineos/theme/tokens.json` | Machine-readable colour, geometry, type and motion tokens |
| `/etc/skel/.config/fluorine/tokens.css` | The single semantic colour file imported by GTK, Waybar, SwayNC and the Flr applications |
| `/usr/share/calamares/branding/fluorineos/` | Calamares branding and stylesheet |
| `/etc/skel/.config/gtk-3.0/` | GTK 3 defaults |
| `/etc/skel/.config/gtk-4.0/` | GTK 4 defaults |
| `/etc/skel/.config/qt5ct/` | Qt 5 defaults |
| `/etc/skel/.config/qt6ct/` | Qt 6 defaults |
| `/etc/dconf/db/local.d/00-fluorine-appearance` | System appearance defaults |
| `/etc/fonts/conf.d/50-fluorineos-alias.conf` | FluorineOS font aliases |

## Icon System

Every icon is drawn on a 24x24 grid with 2px padding, square caps and mitred
joins. Primary geometry uses a 1.5px `#E2E8F0` stroke; one active detail uses a
2px `#B4F03A` stroke or fill. The `-symbolic` variants replace both colours with
`currentColor`, so GTK recolours them for the row or button state.

Panel glyphs are an exception: the status group, `flr-mode`, and `flr-ctl` are
monochrome. Waybar paints them at 16px in every module, and a lime detail on
each would put the accent across the whole bar. Application icons keep one lime
detail because they are identity marks in the launcher.

The theme inherits `Adwaita,hicolor` for icons the desktop does not draw (file
manager content, file-type and device icons). Application artwork is not a
blanket replacement: the names in `tools/generate-icons.py` are the ones the
image's own desktop entries and Settings rows request, including the reverse-DNS
spellings and generic role names listed in `write_aliases()`.

## Token layer

`theme/tokens.css` is the only definition of the eleven surface colours. It is
installed to `~/.config/fluorine/tokens.css` and imported by the GTK 3, GTK 4,
Waybar and SwayNC stylesheets, and by the three Flr applications. Fuzzel,
Hyprland, hyprlock, Kitty and Qt use the same values in formats that cannot
import CSS; `theme/tokens.json` is their machine-readable mirror and is checked
by the desktop contract.

Focused controls use a 2px accent ring, not a 1px outline. Reduced motion is
applied by `flr-config` to GTK 3, GTK 4 and SwayNC as well as Hyprland.

Run `python3 tests/design-system-test.py` after changing an icon, a token, a
theme file, or a toolkit setting. It regenerates the icons in a temporary
directory and fails if the committed artwork, the index, the token mirror, or the
GTK/Qt configuration drifts.

## Install

```sh
sudo apt-get install fluorine-artwork
```

## Build

Requires `dpkg-dev`, `debhelper`, and `librsvg2-bin` on Debian 13 `amd64`.

```sh
git clone https://github.com/FluorineOS/fluorine-artwork.git
cd fluorine-artwork
dpkg-buildpackage -us -uc -b
dpkg-deb -c ../fluorine-artwork_0.9.0_all.deb
```

## License

Released under the MIT License. See [LICENSE](LICENSE) for the full text.

Source: [FluorineOS/fluorine-artwork](https://github.com/FluorineOS/fluorine-artwork)
