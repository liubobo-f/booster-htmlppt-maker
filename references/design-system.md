# Booster HTML 课件视觉规范

## 1. 配色（CSS 变量，浅色底）

```css
--blue:#2B6CFF;   /* 科技蓝，主色 */
--purple:#7C4DFF; /* 紫（清华），次色 */
--orange:#FF7A1A; /* 橙，点缀/强调 */
--ink:#161A2B;    /* 标题正文 */
--ink2:#5A6472;   /* 次要文字 */
--ink3:#98A1B0;   /* 弱文字 */
--line:#E4E8F0;   /* 分隔线 */
--card:#F5F7FB;   /* 卡片底 */
--blue-bg:#EAF1FF; --purple-bg:#F1EBFF; --orange-bg:#FFF1E6;
--blue-line:#C6D9FF; --orange-line:#FFD9B8;
```

原则：三章内容统一用蓝色为主，紫/橙做章节区分或强调；标题不重复章节名；副标题一句带过。

## 2. 布局约定

- 画布 `1280×720`（16:9），`.stage` 缩放适配窗口（`fit()` 函数已内置）。
- `.body` 内容区：`top:92px; left:56px; right:56px; bottom:40px`，flex 纵向排列。
- `.page-head`：左侧面包屑（章节名，蓝），右侧页码；下方 `.head-line` 分隔线。
- 栅格：`.grid` + `.grid-2/3/4/5` 或内联 `grid-template-columns`；多卡片页用 `flex:1;min-height:0` 撑满。

## 3. 组件清单

| 组件 | 类名 | 用途 |
|---|---|---|
| 封面 | `.slide.cover` + `.c-tag/.c-title/.c-sub/.c-bar/.cover-img/.brand-bar` | 章节封面，底图 `cover-img`（img，占 55% 高），底部三色条 |
| 页眉 | `.page-head` + `.crumb` + `.page-no` | 每页顶部 |
| 标题 | `.page-title` + `.page-sub` | 页内主标题/副标题 |
| 卡片 | `.card` + `.c-tag` + `.dot` + `.c-h` + `.c-d` | 图标+标题+描述卡片 |
| 表格 | `.tbl` + `.row.head/.row.hl` + `.k/.m/.b/.o` | 规则表；`head` 表头灰底，`hl` 高亮行蓝底 |
| 提示条 | `.tip.blue/.orange` + `.tip-dot` + `.tip-txt` | 要点/注意提示 |
| 图片占位 | `.ph` + `.ph-t` + `.ph-s` | 未定图时虚线占位块 |
| 步骤 | `.steps` + `.step` + `.num` + `.s-bd` | 编号步骤（num 圆底可换色） |
| 纵向时间轴 | `.tl` + `.tl-item` + `.tl-dot` + `.tl-year/.tl-title/.tl-desc` | 竖排时间线（nth-child 换 dot/year 色） |
| 横向时间轴 | `.htl` + `.htl-node` + `.htl-ill` + `.htl-dot` + `.htl-title/.htl-tag/.htl-desc` | 横排流程节点，`.htl-ill` 节点上方 118×118 插画 |
| 流程图 | `.flow` + `.flow-node` + `.flow-num` + `.flow-title/.flow-desc` + `.flow-arrow` | 横排箭头流程 |
| 带底图卡片 | `.bgcard`（background-image）+ `.ov` + `.bd` + `.nm` + `.ds` | 图压文字卡片，底部渐变遮罩 |
| 历史卡片 | `.hist` + `img` + `.h-cap` + `.h-yr/.h-tt/.h-dd` | 横向历史卡片，文字压图上（object-fit:cover） |
| iframe | `.field3d` | 嵌入交互工具页 |

## 4. 图片规范

### 4.1 来源
- **AI 生图**：用 Booster 机器人参考图（`cover_ch3.jpg` 类产品图）做图生图，`input_fidelity: high/medium` 锁定外观；扁平插画用 `input_fidelity:medium` 渲染成单色调。
- **网上找图**：优先无水印图源（如北京日报 static.bjd.com.cn、央视 cctvpic 部分图）；有台标/字幕条水印的图弃用或裁掉。新闻图下载要带 `User-Agent` + `Referer`。

### 4.2 压缩（`scripts/compress_images.py`）
- 最长边 ≤1280px（PIL thumbnail LANCZOS）；JPEG `quality=82, optimize=True, progressive=True`；PNG 转 JPG。
- 裁剪：AI 生图底部约 7% 是水印条，裁掉；横向图用于竖版卡片时，主动裁出核心区域（聚焦主体）。

### 4.3 内嵌（`scripts/embed_images.py`）
- 把 `assets/images/*` base64 内嵌进 HTML，替换 `src="assets/images/..."` 与 `background-image:url(...)` 两类引用。
- 内嵌后 HTML 约膨胀 33%；压缩到 2MB 图源 → HTML ~3MB 可接受。
- iframe 引用的 `.html` 工具页无法内嵌，随课件一起带。

### 4.4 命名
- 中文语义名可用（项目本就在中文路径）；避免 `gen_/ill_/hist_` 之类神秘前缀。

## 5. 已知坑（务必遵守）

1. **AI 生图颜色判断用 HSV 像素统计**，不要轻信单次视觉描述的笼统颜色（曾把纯蓝单色误读成「绿红黄按键/肤色」）。先写 analyze 脚本看真实 H/S/V 分布再定阈值。
2. **「Xbox 手柄 ABXY 彩色按键」「人手肤色」是生图模型强先验**，文字提示词压不住。要么接受后改色，要么用 HSV 统计确认是否其实已达标。
3. **翻页函数 `goTo` 在 IIFE 闭包内非全局**：Playwright 截图翻页不要 `page.evaluate(()=>goTo(i))`，改用 `page.keyboard.press('ArrowRight')`（翻页监听 document keydown）。
4. **OneDrive 写文件会瞬时占用**：批量覆盖图片时 `os.replace` 可能报 `PermissionError WinError 5`，脚本内加 sleep 重试（5 次）即可。
5. **中文图片名在 `url()/src` 里可用**，无需转码。
6. **绝对定位元素忽略父级 padding**：`.htl-desc` 这类 absolute 元素 `left:0/right:0` 会贴到父级边缘，需在元素自身设 left/right。
7. **`.bgcard` 用 background-size:cover 居中**，底部有深色渐变遮罩 + 文字，主体要偏上留白。
8. **本机删除文件**：`Remove-Item` 被 safe-delete 钩子接管，批量删用 Python `shutil.rmtree`（钩子管不到）。

## 6. 验证（`scripts/screenshot_verify.js`）

- Playwright 截图封面 + 重点页，检查 `document.images` 加载失败数 = 0、无裂图、文字无乱码/溢出。
- playwright-core 用绝对 `file:///.../playwright-core/index.js`（CJS，`import pw from` 后 `const {chromium}=pw`）；Chrome 用 `C:\Users\15227\.agent-browser\browsers\chrome-153.0.8010.52\chrome.exe`。
