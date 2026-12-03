# Booster HTMLPPT Maker

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)

把 Markdown 讲义 / 文档 / 大纲，制作成 Booster（加速进化）品牌风格的**翻页式 HTML 课件**：单文件自包含、16:9 画布、浅色蓝紫橙配色，支持键盘 / 触摸翻页、进度条与目录，可离线打开、不依赖 PowerPoint。

本仓库是一个 Agent Skill 技能包：`SKILL.md` 是技能入口，配合 HTML 模板、视觉规范与三个辅助脚本，即可从一份讲义产出可直接分发的 `.html` 演示文稿。

## 功能特性

- **单文件交付**：图片全部 base64 内嵌，最终产物只有一个 HTML，双击即可离线播放
- **16:9 自适应画布**：1280×720 基准，自动缩放适配任意窗口
- **完整翻页体验**：键盘方向键 / 触摸滑动翻页、淡入切换、进度条、自动生成目录
- **品牌视觉体系**：科技蓝 / 紫 / 橙浅色配色，内置封面、卡片、表格、时间轴、流程图等十余种组件
- **配套工具链**：图片压缩、base64 内嵌、Playwright 截图验证脚本

## 目录结构

```
booster-htmlppt-maker/
├── SKILL.md                      # 技能说明与工作流（Agent 入口）
├── assets/
│   └── template.html             # 翻页课件 HTML 骨架（CSS 组件 + 翻页 JS + 目录构建）
├── references/
│   └── design-system.md          # 配色变量、组件清单、图片规范与已知坑
└── scripts/
    ├── compress_images.py        # PIL 批量压缩图片
    ├── embed_images.py           # 图片 base64 内嵌进 HTML
    └── screenshot_verify.js      # Playwright 截图抽查裂图 / 文字溢出
```

## 工作流程

1. **通读内容，设计分页与视觉**：划分章节与页面，每页一个主题；确定配色与封面 / 章节页，先输出分页清单确认。
2. **取模板**：复制 `assets/template.html` 骨架，不要从零写 HTML。
3. **填内容**：按 `references/design-system.md` 的组件用法，逐页填充 `<section class="slide">`，图片先用 `.ph` 占位块。
4. **准备图片**：AI 生图或网络找图后，压缩并放入图片目录（默认 `assets/images/`）。
5. **内嵌图片**：运行 `embed_images.py` 把图片转为 data URI，得到自包含单文件。
6. **截图验证**：运行 `screenshot_verify.js` 抽查封面与重点页，确认无裂图、无文字溢出。
7. **收尾交付**：只保留最终 HTML；iframe 引用的交互工具页需随课件一起携带。

## 辅助脚本

### 1. 压缩图片 `scripts/compress_images.py`

依赖：Python 3 + [Pillow](https://pypi.org/project/Pillow/)（`pip install Pillow`）

```bash
python scripts/compress_images.py <图片目录> [--max 1280] [--quality 82] [--strip 0.07]
```

- 最长边缩至 ≤1280px，JPEG quality 82，PNG / WebP 统一转 JPG（原文件会被删除）
- `--strip 0.07`：裁掉底部 7%，用于去除 AI 生图的底部水印条
- 内置 OneDrive 等同步目录的文件占用重试（5 次）

### 2. 内嵌图片 `scripts/embed_images.py`

```bash
python scripts/embed_images.py <html路径> <图片目录>
```

- 同时替换 `<img src="...">` 与 CSS `background-image: url(...)` 两类引用
- 按文件名（basename）匹配，HTML 中写相对 / 绝对路径均可，支持中文文件名
- 内嵌后 HTML 体积约膨胀三分之一，2MB 图源产出约 3MB HTML 属正常范围

### 3. 截图验证 `scripts/screenshot_verify.js`

依赖：Node.js + playwright-core，以及本机可用的 Chrome / Chromium。

```bash
node scripts/screenshot_verify.js <html绝对路径或 file:// URL> [输出目录] [页索引，如 0,5,8]
```

- 自动统计裂图数（`document.images` 加载失败）与 `requestfailed` 数量
- 翻页通过模拟 `ArrowRight` / `ArrowLeft` 按键实现（翻页函数位于 IIFE 闭包内，非全局）
- **注意**：脚本顶部的 `playwright-core` 导入路径与 `executablePath` 浏览器路径为作者本机绝对路径，换机器运行前需改成你自己的路径

## 设计规范速览

- **配色（CSS 变量）**：主色蓝 `#2B6CFF`，次色紫 `#7C4DFF`，点缀橙 `#FF7A1A`，浅色卡片底 `#F5F7FB`
- **画布**：1280×720（16:9），`.stage` 自动 fit 缩放
- **组件**：封面、页眉、卡片、规则表格、提示条、编号步骤、纵 / 横向时间轴、流程图、带底图卡片、历史卡片、iframe 交互页等，完整类名与用法见 [`references/design-system.md`](./references/design-system.md)
- **约束**：页面内不做动画，仅保留页面间淡入；iframe 工具页无法 base64 内嵌，需单独携带

## 适用场景

- 把讲义、培训大纲、课程文档快速做成可分发的翻页演示
- 需要离线播放、跨平台打开、不希望安装 PowerPoint 的场合
- 机器人 / AI 教育课程、Booster 品牌培训课件等场景

## License

基于 [MIT License](./LICENSE) 开源，可自由使用、修改与分发。
