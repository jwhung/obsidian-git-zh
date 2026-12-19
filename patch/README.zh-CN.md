[English](README.md) | **简体中文**

# 中文补丁说明

本目录包含生成仓库根目录 `main.js` 的全部补丁材料。补丁针对上游 **v2.40.0** 的发布包 `main.js` 编写，不针对上游 TypeScript 源码。

## 适用版本

- 上游仓库：<https://github.com/Vinzent03/obsidian-git>
- 上游版本：`2.40.0`（Release 附件 `main.js`）
- 上游 `main.js` 的 SHA-256：`6f198f140be39254c410c21998c1bd86f9a077ad415604356382e5dc5836e1a1`
- 本仓库 `main.js` 的 SHA-256：`a95a3ac4eabc8c61e70ea8aa0bbd266234bf00fa0f992e2bc54f287148211011`

## 文件

- `apply.py`：补丁入口脚本。
- `zh-map.json`：中英文文案词库（键为上游英文，值为中文）。
- `zh-wrapper-template.js`：运行时翻译包装。占位符 `__ZH_MAP__` 会在应用时替换为 `zh-map.json` 的内容。

## 重新应用

需要 Python 3 和上游 v2.40.0 的原始 `main.js`：

```bash
python3 patch/apply.py \
  --upstream /path/to/upstream-2.40.0/main.js \
  --output main.js
```

脚本会：

1. 用 `zh-map.json` 翻译命令名称。
2. 对上游构建产物中的界面文案做定向替换（设置、视图、状态栏、通知、对话框等）。
3. 在 `"use strict";` 之后注入运行时翻译包装，以翻译动态生成和通过 Obsidian 组件 API 渲染的设置文案。
4. 如果任何预期片段没有匹配到，脚本会报错退出且不写入输出文件，避免生成半中文版本。

本仓库的 `main.js` 可以严格复现。重新生成后可以用以下命令检查语法（需要 Node.js）：

```bash
node --check main.js
```

## 实现说明

补丁不包含上游源码，只是对上游发布的压缩构建产物做文本替换和运行时包装。运行时包装会拦截 Obsidian 共享组件（`Setting`、文本、按钮、下拉框）的显示文案方法，因此词库中的通用标签在同一次 Obsidian 会话内的其他插件设置里也可能显示为中文；不会改写插件数据或输入值。若需要完全隔离的本地化，应在上游源码层面修改，而不是使用本补丁方式。

## 升级上游

上游发布新版本后，不能直接套用本补丁。需要：

1. 下载新版本发布包 `main.js` 并比对界面文案。
2. 更新 `zh-map.json` 和 `apply.py` 中的定向替换项。
3. 重新运行脚本并用 `node --check` 检查语法。
4. 在 Obsidian 中实际验证界面。

## 许可

补丁材料与上游代码同样遵循 [MIT License](../LICENSE)。上游版权归 Vinzent03 与 Denis Olehov；中文修改部分由 jwhung 维护。
