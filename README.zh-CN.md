[English](README.md) | **简体中文**

# Obsidian Git 中文版

**非官方简体中文维护版**。本项目基于 [Vinzent03/obsidian-git](https://github.com/Vinzent03/obsidian-git) 的 **v2.40.0**，原项目作者为 [Vinzent03](https://github.com/Vinzent03) 和 Denis Olehov。本项目与原作者及其团队无关，不代表官方版本。

原项目：<https://github.com/Vinzent03/obsidian-git>  
上游许可：[MIT License](https://github.com/Vinzent03/obsidian-git/blob/master/LICENSE)

## 功能

在保留上游插件全部 Git 功能的基础上，将界面文案翻译为简体中文：

- 插件设置界面
- 命令面板中的 Git 命令
- 源代码管理视图、提交菜单和差异视图标题
- 状态栏提示
- 常见操作通知、错误提示和对话框文案

插件的核心 Git 逻辑未做修改。自动提交、自动推送、自动拉取等设置保持上游默认值（默认关闭）。

## 安装

本仓库使用独立的插件 ID `obsidian-git-zh`，不会与官方插件的 ID `obsidian-git` 冲突。

1. 在 Obsidian 中停用官方 Git 插件（如果已安装），避免两个插件同时操作同一个仓库。
2. 在本机 Vault 目录下创建 `.obsidian/plugins/obsidian-git-zh/`。
3. 将本仓库根目录的 `main.js`、`manifest.json`、`styles.css` 三个文件复制进去。
4. 重启或重新加载 Obsidian，然后进入 **设置 → 第三方插件**，启用 **Git 中文版**。

安装后，左侧功能区会显示「打开 Git 源代码管理」，命令面板中的命令前缀为「Git 中文版」。

桌面端的 GitHub 身份与提交作者配置位于插件设置的「提交作者」区域。推送和拉取沿用系统 Git 的认证方式（例如 macOS 钥匙串），本仓库不保存也不分发任何令牌或凭据。

## 仓库结构

```text
.
├── LICENSE                         上游 MIT 许可证
├── README.md                       英文说明
├── README.zh-CN.md                 简体中文说明（本文件）
├── manifest.json                   插件清单（ID：obsidian-git-zh）
├── main.js                         已应用中文补丁的插件主文件
├── styles.css                      上游插件样式
└── patch/
    ├── README.md                   补丁说明（英文）
    ├── README.zh-CN.md             补丁说明（简体中文）
    ├── apply.py                    可复现的补丁脚本
    ├── zh-map.json                 中文词库
    └── zh-wrapper-template.js      运行时文案翻译包装
```

仓库根目录的 `main.js` 由上游 v2.40.0 的 `main.js` 配合 `patch/` 目录中的词库和脚本生成，可用如下命令复核：

```bash
python3 patch/apply.py --upstream /path/to/upstream-2.40.0/main.js --output main.js
```

## 兼容性

- 基于上游 **v2.40.0**，仅针对该版本的构建产物适配。
- 已在 macOS 的 Obsidian 1.12.7 上验证桌面端界面。
- 移动端、Windows 和上游其他版本未测试。

中文补丁是对上游编译后的 `main.js` 做文案替换，不包含上游 TypeScript 源码。上游发布新版本后，需要按 [patch/README.zh-CN.md](patch/README.zh-CN.md) 重新适配。

## 改动内容

- 将设置界面、命令面板、菜单、视图标签、状态栏、通知和常见对话框文案翻译为简体中文。
- 将 `manifest.json` 的插件 ID 设为 `obsidian-git-zh`，名称为「Git 中文版」，版本为 `2.40.0-zh.1`。
- 保留上游作者信息、功能逻辑和默认行为。
- `main.js` 中注入运行时翻译包装并对显示文案做替换，详见 [patch/README.zh-CN.md](patch/README.zh-CN.md)。

## 捐赠说明

**本插件的捐赠功能和链接是捐赠给原作者，不是给中文版维护者。**

插件设置中显示的「支持原作者」「捐赠给原作者」以及 Ko-fi 按钮，均指向上游原作者 Vinzent03 的捐赠页面：<https://ko-fi.com/vinzent>。捐赠款项归原作者所有；中文版维护者 jwhung 不接受捐赠。

## 许可

- 上游代码及原始许可：Copyright (c) 2020 Vinzent03, Denis Olehov，MIT License。
- 本仓库中的中文翻译及修改：Copyright (c) 2026 jwhung，同样以 MIT License 发布。
- 完整许可文本见 [LICENSE](LICENSE)。

请在使用或分发时保留 `LICENSE` 及上述原作者署名。原项目的捐赠链接仍保留在 `manifest.json` 中，以支持上游作者：[ko-fi.com/vinzent](https://ko-fi.com/vinzent)。
