# wejons-spec

WeJons（新加坡小学数学 app）的设计图和开发 spec。iOS 与 Android 都以这个仓为准。

- `wejons-spec`：设计 + spec（Claude）
- `wejons-ios`：原生 iOS（Claude）
- `wejons-android`：原生 Android（Gemini，依照这里的 spec 开发）

## 设计版本

正式版：**Version 1.1**（草地、无 logo；Name 页与 v1.0 共用 `design/v1.0/02-name.png`）。每张图都含 iPad 横屏、iPad 竖屏、iPhone 竖屏。

| 版本 | 背景 | Logo | Welcome（选年级） | Name（填名字） |
|---|---|---|---|---|
| 1.0 | 草地 | 有 | [图](design/v1.0/01-welcome.png) | [图](design/v1.0/02-name.png) |
| 1.1 | 草地 | 无 | [图](design/v1.1/01-welcome.png) | 同 1.0 |
| 2.0 | 阳光海边 | 有 | [图](design/v2.0/01-welcome.png) | [图](design/v2.0/02-name.png) |
| 2.1 | 阳光海边 | 无 | [图](design/v2.1/01-welcome.png) | 同 2.0 |

## 目录

- `design/v*/`：各稳定版的设计图
- `design/assets/`：吉祥物 Jons 的 12 个表情（SVG）
- `design/source/`：可编辑源文件。`g13.py` = 1.0，`g14.py` = 1.1，`g20.py` = 2.0，`g21.py` = 2.1（其余 `g*.py` 是它们依赖的文件）

重新出图：`cd design/source && npm i && node render.js`
