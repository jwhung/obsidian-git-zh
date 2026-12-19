**English** | [简体中文](README.zh-CN.md)

# Chinese Localization Patch Notes

This directory contains everything used to generate the root `main.js` in this repository. The patch is written for the upstream **v2.40.0** release bundle `main.js`, not for the upstream TypeScript source.

## Target version

- Upstream repository: <https://github.com/Vinzent03/obsidian-git>
- Upstream version: `2.40.0` (release asset `main.js`)
- Upstream `main.js` SHA-256: `6f198f140be39254c410c21998c1bd86f9a077ad415604356382e5dc5836e1a1`
- `main.js` in this repository SHA-256: `a95a3ac4eabc8c61e70ea8aa0bbd266234bf00fa0f992e2bc54f287148211011`

## Files

- `apply.py` — patch entry point.
- `zh-map.json` — English-to-Chinese display-string dictionary (upstream English keys, Chinese values).
- `zh-wrapper-template.js` — runtime translation wrapper. The `__ZH_MAP__` placeholder is replaced with the contents of `zh-map.json` when the patch is applied.

## Reapplying the patch

Python 3 and the original upstream v2.40.0 `main.js` are required:

```bash
python3 patch/apply.py \
  --upstream /path/to/upstream-2.40.0/main.js \
  --output main.js
```

The script:

1. Translates command names using `zh-map.json`.
2. Applies targeted replacements to UI strings in the upstream bundle (settings, views, status bar, notifications, dialogs, and so on).
3. Injects a runtime translation wrapper after `"use strict";` to localize dynamically generated settings text and text rendered through the Obsidian component API.
4. Exits with an error and does not write the output file if any expected upstream snippet is missing, so it never produces a partially localized build by accident.

The `main.js` in this repository is reproducible with this procedure. After regenerating it, check the syntax with Node.js:

```bash
node --check main.js
```

## Implementation notes

The patch does not include upstream source. It performs text replacement and adds a runtime wrapper to the compiled bundle released upstream. The runtime wrapper intercepts the display-string methods of shared Obsidian components (`Setting`, text, button, and dropdown components). Generic labels from the dictionary may therefore also appear in Chinese in other plugins' settings during the same Obsidian session; it does not alter plugin data or input values. For fully isolated localization, modify the upstream source instead of using this bundle-patching approach.

## Updating upstream

A new upstream release cannot use this patch as-is. To update:

1. Download the new release's `main.js` and compare its UI strings.
2. Update `zh-map.json` and the targeted replacements in `apply.py`.
3. Rerun the script and check the syntax with `node --check`.
4. Verify the interface in Obsidian.

## License

The patch materials and upstream code are both released under the [MIT License](../LICENSE). Upstream copyright belongs to Vinzent03 and Denis Olehov; the Chinese changes are maintained by jwhung.
