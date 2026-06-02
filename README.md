# 小红书竖版卡片生成器

> 使用 HTML/CSS + Playwright 自动生成高质量小红书竖版系列图（3:4 比例）

## ✨ 效果

- **尺寸**: 1080×1440 (3:4 竖版)
- **风格**: 白底极简、信息卡片
- **适用**: 多图教程、功能列表、步骤演示、工具推荐

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install playwright
playwright install chromium
```

### 2. 作为 AI Skill 使用

将本项目放入你的 AI 编程工具的 Skills 目录：

```
.agent/skills/xhs-big-cards/     # Claude Code
.cursor/skills/xhs-big-cards/    # Cursor
```

然后在对话中输入：

```
/xhs-big-cards 你的草稿文件.md
```

AI 会自动：
1. 分析内容，规划卡片序列（封面 → 内容图 × N → 结尾图）
2. 参考设计规范和模板库生成 HTML
3. 调用 Playwright 截图输出 PNG

### 3. 独立使用截图脚本

如果你已经有 HTML 卡片文件：

```bash
# 单个文件
python scripts/screenshot.py card.html

# 批量处理
python scripts/screenshot.py ./html_dir ./output_dir
```

## 📁 项目结构

```
xiaohongshu-card-generator/
├── SKILL.md                  # AI Skill 入口文件
├── references/
│   ├── design-specs.md       # 设计规范（配色/字体/间距/组件）
│   └── card-templates.md     # HTML 模板库（6 种模板）
├── scripts/
│   └── screenshot.py         # Playwright 批量截图脚本
└── examples/                 # 示例
```

## 🎨 设计规范

### 配色

| 用途 | 色值 |
|------|------|
| 背景 | `#F5F5F7` |
| 卡片 | `#FFFFFF` |
| 主文字 | `#1A1A2E` |
| 强调（科技蓝） | `#2979FF` |
| 强调（品质紫） | `#7C4DFF` |

### 字号层级

| 层级 | 字号 | 用途 |
|------|------|------|
| H1 | 72-92px | 封面主标题 |
| H2 | 48px | 卡片标题 |
| Body | 32px | 正文 |
| Small | 24px | 辅助说明 |

详见 [references/design-specs.md](references/design-specs.md)

## 📐 模板库

内置 6 种卡片模板：

| 类型 | 模板 | 适用场景 |
|------|------|---------|
| 封面 | 模板 A（双品牌白底） | 工具介绍、版本更新 |
| 封面 | 模板 B（左对齐装饰） | 通用封面 |
| 封面 | 模板 V（视频封面白底） | 视频内容 |
| 内容 | 编号要点列表 | 步骤教程 |
| 内容 | 卡片式 Grid | 功能对比 |
| 列表 | Checklist 风格 | 清单类内容 |
| 对比 | 左右对比 | Before/After |
| 结尾 | 纯问题式 | 互动引导 |

详见 [references/card-templates.md](references/card-templates.md)

## 🔧 自定义

### 修改配色

编辑 `references/design-specs.md` 中的"配色方案"章节，所有模板会自动适配。

### 添加新模板

在 `references/card-templates.md` 中添加新的 HTML 模板即可。

### 修改截图尺寸

修改 `scripts/screenshot.py` 中的 viewport 参数：

```python
page = await browser.new_page(viewport={"width": 1080, "height": 1440})
```

## 📝 工作原理

```
草稿文本 → AI 分析内容结构 → 匹配模板 → 生成 HTML → Playwright 截图 → PNG 输出
```

1. AI 读取你的草稿 Markdown 文件
2. 根据内容结构规划卡片序列（通常 5-7 张）
3. 参考 `design-specs.md` 的配色/字体规范
4. 从 `card-templates.md` 选择合适的模板
5. 填充内容，生成独立的 HTML 文件
6. 调用 `screenshot.py` 批量截图为 PNG

## 📋 环境要求

- Python 3.8+
- Playwright (`pip install playwright`)
- Chromium（通过 `playwright install chromium` 安装）
- 支持 AI Skill 的编程工具（Claude Code / Cursor / QoderWork 等）

## 🤝 贡献

欢迎 PR！特别欢迎：
- 新的卡片模板
- 新的配色方案
- 其他平台适配（抖音、公众号等）

## 📄 许可证

Apache License 2.0 — 详见 [LICENSE](LICENSE)
