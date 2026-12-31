# Panel Rounder

Round the corners of your Xfce panels, without editing any files. Pick a panel,
slide the roundness, press Apply. Got two panels and only want one rounded?
That's what it was made for.

> **This is new.** It works, but few people have tried it yet. Please
> [report problems](https://github.com/Triqstr/panel-rounder/issues).

![The Panel Rounder window, with a rounded panel at the bottom of the screen](images/panel-rounder.png)

## What you need

- Xfce with **panel version 4.20 or newer**. To check, run `xfce4-panel --version`.
- A Debian-type system for the ready-made package (Debian, Ubuntu, Mint,
  SparkyLinux).

## Install

1. Download the `.deb` file from the
   [Releases page](https://github.com/Triqstr/panel-rounder/releases).
2. Install it, using the name of the file you downloaded:

   ```
   sudo apt install ~/Downloads/panel-rounder_1.2_all.deb
   ```

It appears in the menu under Settings. To update, do the same with the newer file.

## Use

- Each panel keeps its own roundness, and you can choose which corners to round.
- Your panels disappear for a second or two when you press Apply, because they
  have to restart.
- To undo it, slide the roundness to **Off** and press Apply.

### Invisible spacing

Some panel items, like Whisker Menu, draw a square background that covers a
round corner. The app warns you and offers to add invisible spacing (transparent
separators) at that end of the panel.

Turning roundness off doesn't remove the spacing. To remove it, right-click the
panel, choose Panel > Panel Preferences > Items, and delete the extra separators.

### If something looks off

- **Black corners:** compositing is off. The app shows a **Turn on** button.
- **Faint square shadow at the corners:** open Window Manager Tweaks >
  Compositor and turn off shadows under dock windows.

## What it changes

- It adds one marked section to `~/.config/gtk-3.0/gtk.css` and leaves the rest
  alone. If you already had that file, the original is saved beside it as
  `gtk.css.before-panel-rounder`.
- If you accept the spacing, it adds separators to that panel's item list.

## Uninstall

Set the roundness to Off first, then run `sudo apt remove panel-rounder`.

## Build the package yourself

Run `./build-deb.sh`. It only needs `dpkg-deb`.

## Support

If this helps you, you can [support my work on Ko-fi](https://ko-fi.com/futureflow).
This goes to me, not the Xfce team.

## Credits

Written with Claude, Anthropic's AI, and tested by [Triqstr](https://github.com/Triqstr).

## License

[GPL v3](LICENSE) or later. This is not an official Xfce project.
