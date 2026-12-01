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
| `/usr/share/icons/Fluorine/` | Fluorine SVG icon theme |
| `/usr/share/plymouth/themes/fluorine/` | Plymouth boot splash |
| `/usr/share/grub/themes/fluorine/` | GRUB2 boot menu theme |
| `/usr/share/fastfetch/` | fastfetch configuration and logo |
| `/usr/share/calamares/branding/fluorineos/` | Calamares branding and stylesheet |
| `/etc/skel/.config/gtk-3.0/` | GTK 3 defaults |
| `/etc/skel/.config/gtk-4.0/` | GTK 4 defaults |
| `/etc/skel/.config/qt5ct/` | Qt 5 defaults |
| `/etc/skel/.config/qt6ct/` | Qt 6 defaults |
| `/etc/dconf/db/local.d/00-fluorine-appearance` | System appearance defaults |
| `/etc/fonts/conf.d/50-fluorineos-alias.conf` | FluorineOS font aliases |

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
dpkg-deb -c ../fluorine-artwork_0.8.2_all.deb
```

## License

Released under the MIT License. See [LICENSE](LICENSE) for the full text.

Source: [FluorineOS/fluorine-artwork](https://github.com/FluorineOS/fluorine-artwork)
