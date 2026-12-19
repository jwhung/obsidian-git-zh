**English** | [简体中文](README.zh-CN.md)

# Obsidian Git — Simplified Chinese Edition (Unofficial)

**Unofficial Simplified Chinese maintenance build.** This project is based on **v2.40.0** of [Vinzent03/obsidian-git](https://github.com/Vinzent03/obsidian-git). The original project was created by [Vinzent03](https://github.com/Vinzent03) and Denis Olehov. This project is not affiliated with or endorsed by the original authors or their team.

- Upstream repository: <https://github.com/Vinzent03/obsidian-git>
- Upstream license: [MIT License](https://github.com/Vinzent03/obsidian-git/blob/master/LICENSE)

## Features

This build keeps all upstream Git features and translates the interface into Simplified Chinese:

- Plugin settings
- Git commands in the command palette
- Source Control view, commit menu, and diff view titles
- Status bar messages
- Common operation notices, error messages, and dialog text

The core Git logic is unchanged. Automatic commit, automatic push, and automatic pull keep the upstream defaults (disabled).

## Installation

This repository uses the separate plugin ID `obsidian-git-zh`, so it does not collide with the official plugin ID `obsidian-git`.

1. Disable the official Git plugin in Obsidian, if installed, so that two plugins do not operate on the same repository.
2. Create `.obsidian/plugins/obsidian-git-zh/` inside your Vault.
3. Copy `main.js`, `manifest.json`, and `styles.css` from the root of this repository into that folder.
4. Restart or reload Obsidian, then enable **Git 中文版** under **Settings → Community plugins**.

After installation, the ribbon shows "打开 Git 源代码管理" and commands in the command palette are prefixed with "Git 中文版".

On desktop, the GitHub identity and commit-author settings are under "提交作者" in the plugin settings. Push and pull authentication uses your system Git credentials (for example, the macOS Keychain). This repository does not store or distribute tokens or credentials.

## Repository layout

```text
.
├── LICENSE                         Upstream MIT license
├── README.md                       English documentation (this file)
├── README.zh-CN.md                 Simplified Chinese documentation
├── manifest.json                   Plugin manifest (ID: obsidian-git-zh)
├── main.js                         Plugin bundle with the Chinese patch applied
├── styles.css                      Upstream plugin stylesheet
└── patch/
    ├── README.md                   Patch notes (English)
    ├── README.zh-CN.md             Patch notes (Simplified Chinese)
    ├── apply.py                    Reproducible patch script
    ├── zh-map.json                 Chinese translation dictionary
    └── zh-wrapper-template.js      Runtime text-translation wrapper
```

The root `main.js` is generated from the upstream v2.40.0 `main.js` using the dictionary and script under `patch/`. You can reproduce it with:

```bash
python3 patch/apply.py --upstream /path/to/upstream-2.40.0/main.js --output main.js
```

## Compatibility

- Based on upstream **v2.40.0**; the patch targets that release bundle only.
- Verified on the desktop interface in Obsidian 1.12.7 on macOS.
- Mobile, Windows, and other upstream versions have not been tested.

The Chinese patch works on the compiled upstream `main.js`; no upstream TypeScript source is included. New upstream releases require re-adaptation as described in [patch/README.md](patch/README.md).

## What changed

- Translated the settings UI, command palette, menus, view labels, status bar, notifications, and common dialog text into Simplified Chinese.
- Set the plugin ID in `manifest.json` to `obsidian-git-zh`, with the display name "Git 中文版" and version `2.40.0-zh.1`.
- Preserved upstream author information, functional logic, and default behavior.
- Injected a runtime translation wrapper into `main.js` and replaced display strings; see [patch/README.md](patch/README.md) for details.

## Donations

**Donation features and links in this plugin go to the original author, not to the Chinese-edition maintainer.**

The "支持原作者" (Support the original author), "捐赠给原作者" (Donate to the original author), and Ko-fi controls in the plugin settings all point to the upstream author Vinzent03's donation page: <https://ko-fi.com/vinzent>. Donations belong to the original author; the Chinese-edition maintainer jwhung does not accept donations.

## License

- Upstream code and original license: Copyright (c) 2020 Vinzent03, Denis Olehov, MIT License.
- Chinese translation and modifications in this repository: Copyright (c) 2026 jwhung, also released under the MIT License.
- The complete license text is in [LICENSE](LICENSE).

Please retain `LICENSE` and the original author attribution when using or redistributing this project. The upstream donation link remains in `manifest.json` to support the original author: [ko-fi.com/vinzent](https://ko-fi.com/vinzent).
