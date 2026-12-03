---
name: booster-htmlppt-maker
description: This skill should be used when the user wants to turn a Markdown course script, lecture notes, outline, or document into a page-flipping HTML presentation (翻页 HTML 课件 / 演示页面) in Booster Robotics (加速进化) brand style — a single self-contained 16:9 file with a light blue/purple/orange color scheme, keyboard/touch navigation, progress bar, and table of contents. It covers visual design, slide layout, image sourcing (AI generation or web download), image compression, base64 embedding, and Playwright screenshot verification. Trigger on phrases like 做课件, 翻页HTML, HTML课件, 演示页面, 培训课件, 把讲义做成PPT.
agent_created: true
---

# Booster HTMLPPT Maker

把 Markdown 讲义 / 文档 / 大纲，制作成 Booster（加速进化）品牌风格的**翻页式 HTML 课件**：单文件自包含、16:9 画布、浅色蓝紫橙配色、键盘/触摸翻页、进度条 + 目录。

## When to Use

- 用户要求「把讲义/文档/大纲做成翻页 HTML 课件 / 演示页面 / PPT」。
- 需要一份可分发、可离线打开、不依赖 PowerPoint 的演示文稿。
- 用户提到 Booster 品牌、机器人课程、培训课件等场景。

## Workflow

遵循用户偏好的节奏：**先出视觉与分页方案 → 确认后再写码 → 出样例 → 测试 → 批量**。不要在未确认分页设计前直接写整份 HTML。

1. **先读内容，设计分页与视觉**
   - 通读源文档，划分章节与页面（每页一个主题，避免超载）。
   - 确定配色（默认蓝 `#2B6CFF` / 紫 `#7C4DFF` / 橙 `#FF7A1A` 浅色底）与封面/章节页。
   - 用文字向用户列出「分页清单 + 每页版式」，确认后再动手。

2. **取模板**：从 `assets/template.html` 复制骨架（含全部 CSS 组件 + 翻页 JS）。不要从零写 HTML。

3. **填内容**：按 `references/design-system.md` 的组件用法，逐页填充 `<section class="slide">`。图片先用 `.ph` 占位块或 `PLACEHOLDER` 占位。

4. **准备图片**：见 `references/design-system.md` 的「图片规范」——AI 生图（用 Booster 参考图 + input_fidelity）或网上找图，然后压缩 + base64 内嵌。

5. **嵌入图片**：运行 `scripts/embed_images.py` 把 `assets/images/` 下的图 base64 内嵌进 HTML，实现单文件自包含。

6. **截图验证**：运行 `scripts/screenshot_verify.js` 抽查封面、重点页，确认无裂图、无文字溢出。

7. **收尾**：清理临时脚本与中间产物；交付目录只留最终 HTML（+ 必要的 iframe 工具页）。

## 关键约束

- **单文件优先**：图片一律 base64 内嵌，最终交付只需一个 `.html`。
- **页面内无动画**，仅页面间淡入切换。
- **图片不要标注「AI 生成」**。
- 若页面要嵌入交互工具页（球场 3D、战术板等），用 `<iframe>` 引用，这些无法内嵌、需随课件一起带。
- 生成图颜色判断**以 HSV 像素统计为准**，不要轻信单次视觉描述（详见 design-system 的「已知坑」）。

## Resources

- `assets/template.html` —— 完整 HTML 骨架（CSS 组件 + 翻页 JS + 目录构建），直接复制填内容。
- `references/design-system.md` —— 配色变量、全部组件用法、图片规范、已知坑。
- `scripts/compress_images.py` —— PIL 批量压缩图片（≤1280px、q82、PNG 转 JPG、裁底部水印）。
- `scripts/embed_images.py` —— 把 `assets/images/*` base64 内嵌进 HTML（img src 与 background-image 两类引用）。
- `scripts/screenshot_verify.js` —— Playwright 截图抽查指定页，检查裂图/文字。
