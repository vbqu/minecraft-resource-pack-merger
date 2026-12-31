# Minecraft Resource Pack Merger · PackWeave

Merge two Minecraft Java resource packs in your browser. Keep the textures from one pack, the translations from another, and see every overlapping file before you export.

**[Download the ZIP](https://github.com/vbqu/minecraft-resource-pack-merger/archive/refs/heads/main.zip)** · MIT · by [vbqu](https://github.com/vbqu)

![PackWeave showing two example packs with combined translations and sound definitions](preview.png)

## Start in 30 seconds

1. Extract the entire download and open **index.html** in a recent Chromium browser. Keep **fflate.js** beside it.
2. Click **Try example** or drop a ZIP into each slot. Put the pack you generally prefer in B.
3. Choose A or B for each conflict. Search for a path like `lang/` to narrow the list. The bulk buttons affect **all** conflicts, even hidden ones.
4. Click **Download merged ZIP**. Check the result in your target game version before sharing.

Everything runs offline. Reloading clears your choices. Replacing either pack or starting the example also resets selections.

### Optional Windows setup

Run **Install.cmd** after extracting. It copies the app to `%LOCALAPPDATA%\Programs\PackWeave` and adds **PackWeave.cmd** to your Start menu. To uninstall, delete that folder and the launcher in `%APPDATA%\Microsoft\Windows\Start Menu\Programs`.

## What happens to my files?

| Input | Output |
| --- | --- |
| A path appears only once | Copied unchanged |
| Same path and identical bytes | One copy |
| Same path and different bytes | B by default, with a choice for each path |
| Compatible language or sound JSON | Optional **Combine** merges top-level keys |

For example, A has `{"hello":"Hey","bye":"Bye"}` and B has `{"hello":"Hi"}`. **Combine** produces `{"hello":"Hi","bye":"Bye"}`. If both packs define the same sound event, B replaces the entire event, including its sound list.

Combine requires two UTF-8 JSON objects totaling at most 2 MB under `assets/<namespace>/lang/*.json` or `assets/<namespace>/sounds.json`. It reformats JSON. Models, textures and metadata are whole-file choices.

## Limits

- Use trusted Java edition ZIPs with a JSON **pack.mcmeta** at the root. Each input is limited to 64 MiB compressed and declared expanded size, with up to 5,000 entries. Large merges can pause the tab.
- Paths are case-sensitive. Check for extra files before distributing your ZIP. The merger includes files outside the assets directory.
- Pick metadata compatible with your game version. PackWeave does not validate game formats, resolve model IDs, convert Bedrock packs or merge server plugin configurations.
- The example uses synthetic data. No game assets are bundled.

## Development

Edit **index.html** directly. ZIP support comes from the bundled [fflate 0.8.2](https://github.com/101arrowz/fflate) UMD build ([license](LICENSE-fflate)).

Run the offline browser checks with Python 3 and Playwright.

```sh
python -m pip install playwright
python -m playwright install chromium
python test.py
```

Set `SCREENSHOT=1` to refresh the preview. Set `CHROMIUM` to use a local Chromium executable.
