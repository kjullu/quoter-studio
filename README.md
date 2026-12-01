# Quoter Studio

Make an inspirational quote image from your own picture, quote and name. Quoter Studio is a standalone editor inspired by Equicord's Quoter plugin.

Pick a picture, then drag and zoom it until the face sits where you want it. You can put the picture left, right, on top, behind the text or in a small circle, and export at 2:1, square or 4:5 as a PNG or GIF. The editor processes your picture and text locally.

![Quoter Studio with a quote image on the left and the picture, text and layout settings on the right](docs/screenshot.png)

*The default layout: black and white picture on the left, quote and name on the right.*

## Run it

Open `index.html` in a browser. This version contacts Google Fonts for fonts and jsDelivr when you export a GIF.

To get a single file that works offline, build it with Python 3:

```sh
python3 build.py
```

This writes `dist/index.html` (about 600 KB) with the fonts and GIF encoder embedded. The build downloads them once, so it needs internet itself. `dist/` is not committed.

The **Copy image** button is hidden when the page is served over plain `http://` from another machine, such as a LAN address, because browsers only allow copying images on secure pages. Opened from disk, on `localhost` or on `https://`, it shows up. Download works everywhere. Your text and settings are saved in the browser's local storage when the page is allowed to use it.

## Acknowledgements

The image layout, sizes and the way the quote text shrinks to fit follow the [Quoter plugin](https://equicord.org/plugins/Quoter) by Samwich, thororen, neoarz and prism, part of [Equicord](https://github.com/Equicord/Equicord). GIF export uses [gifenc](https://github.com/mattdesl/gifenc) by Matt DesLauriers.

## GitHub Pages

Set **Settings → Pages → Source** to **GitHub Actions**. The workflow builds and deploys the self-contained page on pushes to `main`. You can also run it from the Actions tab. The deployed page embeds the fonts and GIF encoder, so visitors' browsers use only the site itself.

## License

Quoter Studio is licensed under [GPL-3.0-or-later](LICENSE), matching the [upstream Quoter source](https://github.com/Equicord/Equicord/tree/main/src/equicordplugins/quoter). That source carries the copyright notice “Copyright (c) 2025 Vendicated and contributors”.

The [third-party notices](THIRD_PARTY_NOTICES.txt) cover the fonts and GIF encoder. The offline build includes those notices in the HTML.
