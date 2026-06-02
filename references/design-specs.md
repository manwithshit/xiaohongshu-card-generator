# 设计规范 - 小红书竖版教程卡片

## 画布尺寸

```
宽度: 1080px
高度: 1440px
比例: 3:4 (竖版)
内边距: 60-80px
```

---

## 配色方案

### 主色调 - 白底极简

| 用途 | 颜色 | 色值 |
|------|------|------|
| 背景 | 浅灰 | `#F5F5F7` |
| 卡片背景 | 纯白 | `#FFFFFF` |
| 主文字 | 深灰/黑 | `#1A1A2E` 或 `#333333` |
| 辅助文字 | 中灰 | `#666666` 或 `#888888` |
| 分隔线 | 淡灰 | `#EEEEEE` |

### 强调色选项

根据内容主题选择一个强调色：

| 主题 | 颜色 | 色值 | 适用场景 |
|------|------|------|----------|
| 科技蓝 | 蓝色 | `#2979FF` | AI、工具、效率 |
| 活力橙 | 橙色 | `#FF6B35` | 教程、技巧 |
| 品质紫 | 紫色 | `#7C4DFF` | 高端、创意 |
| 成长绿 | 绿色 | `#00BFA5` | 学习、成长 |
| 热情红 | 红色 | `#FF4757` | 重要提醒 |

### 渐变背景（可选）

```css
/* 微妙渐变 - 增加高级感 */
background: linear-gradient(180deg, #FFFFFF 0%, #F8F9FA 100%);

/* 左侧色带渐变 */
border-left: 6px solid linear-gradient(180deg, #2979FF, #7C4DFF);
```

---

## 字体规范

### 字体家族

```css
/* 推荐字体栈 */
font-family: 
  "PingFang SC",           /* macOS 苹方 */
  "Microsoft YaHei",       /* Windows 微软雅黑 */
  "Noto Sans SC",          /* Google 思源黑体 */
  "Helvetica Neue", 
  Arial, 
  sans-serif;
```

### 字号层级

| 层级 | 字号 | 字重 | 行高 | 用途 |
|------|------|------|------|------|
| H1 | 72px | 700 | 1.2 | 封面主标题 |
| H2 | 48px | 600 | 1.3 | 卡片标题 |
| H3 | 36px | 600 | 1.4 | 小节标题 |
| Body | 32px | 400 | 1.6 | 正文内容 |
| Small | 24px | 400 | 1.5 | 辅助说明 |

---

## 间距系统

### 基础单位

```
基础单位: 8px
常用间距: 16px, 24px, 32px, 48px, 64px
```

### 间距应用

| 位置 | 间距 |
|------|------|
| 卡片内边距 | 60-80px |
| 标题与内容 | 48px |
| 段落间距 | 32px |
| 列表项间距 | 24px |
| 元素内间距 | 16px |

---

## 组件样式

### 卡片容器

```css
.card {
  width: 1080px;
  height: 1440px;
  padding: 60px;
  background: #FFFFFF;
  box-sizing: border-box;
}
```

### 编号圆点

```css
.number-badge {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background: #2979FF;
  color: white;
  font-size: 24px;
  font-weight: 600;
  display: flex;
  align-items: center;
  justify-content: center;
}
```

### 要点条目

```css
.point-item {
  display: flex;
  align-items: flex-start;
  gap: 20px;
  padding: 24px 0;
  border-bottom: 1px solid #EEEEEE;
}

.point-item:last-child {
  border-bottom: none;
}
```

### 高亮框

```css
.highlight-box {
  background: linear-gradient(135deg, #F0F7FF 0%, #E8F4FF 100%);
  border-left: 4px solid #2979FF;
  padding: 24px 32px;
  border-radius: 0 12px 12px 0;
  margin: 24px 0;
}
```

### 标签

```css
.tag {
  display: inline-block;
  padding: 8px 16px;
  background: #F5F5F5;
  color: #666666;
  font-size: 20px;
  border-radius: 20px;
  margin-right: 12px;
}

.tag.primary {
  background: #E3F2FD;
  color: #2979FF;
}
```

---

## 图标使用

### Emoji 图标（推荐）

简单直接，无需额外资源：

```
✨ 亮点     📌 重点     💡 提示
🎯 目标     🔥 热门     ⚡ 快速
📦 工具     🎨 设计     💻 代码
✅ 完成     ❌ 避免     ⚠️ 注意
```

### SVG 图标

如需自定义图标，使用内联 SVG：

```html
<svg width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="..." stroke="currentColor" stroke-width="2"/>
</svg>
```

---

## 响应式注意

虽然输出尺寸固定，但设计时考虑：

- 文字不要太小（最小 24px）
- 点击区域足够大
- 对比度清晰（WCAG AA 标准）
- 关键信息在视觉焦点区域

---

## 封面特殊规范

封面需要更强的视觉冲击力：

```css
.cover {
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
  padding: 80px;
}

.cover-title {
  font-size: 72px;
  font-weight: 700;
  line-height: 1.2;
  margin-bottom: 32px;
}

.cover-subtitle {
  font-size: 32px;
  color: #666666;
  max-width: 800px;
}

.cover-badge {
  position: absolute;
  top: 60px;
  right: 60px;
  padding: 12px 24px;
  background: #2979FF;
  color: white;
  border-radius: 8px;
  font-size: 24px;
}
```

---

## 结尾卡片规范

结尾不承载行动号召（CTA）。结尾是一个情绪收口——用一个与文章主题呼应的、干净的问题让人停一下。

**原则**：
- 不用点赞/收藏/关注按钮
- 不用品牌水印
- 不加任何装饰元素
- 只有一句话：沁人心脾的问题
- 可选底部极小标注（工具名、项目名等），灰色

```css
.ending {
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
  background: #FFFFFF;
}

.question {
  font-size: 64px;
  font-weight: 700;
  line-height: 1.5;
  color: #1A1A2E;
  max-width: 800px;
  letter-spacing: -1px;
}

.question .hl {
  color: #2979FF;  /* 关键词强调 */
}

.hint {
  margin-top: 80px;
  font-size: 28px;
  color: #CCCCCC;
  letter-spacing: 4px;
}
```

---

## 封面规范 (Cover) ⭐

> 封面是用户第一眼看到的内容，需要简洁有力、突出品牌。

### 通用原则

| 原则 | 说明 |
|------|------|
| **参考图优先** | 如果用户提供了参考图，优先使用用户的参考图风格 |
| **品牌原始 Logo** | 使用品牌官方 Logo（SVG），不做卡通化处理 |
| **不使用 Emoji** | Logo 区域避免使用 emoji 装饰（如 ✨） |

### 背景

```css
/* 封面使用浅灰背景，让白色截图有层次感 */
body {
  background: #F5F5F7;
}
```

### 布局

```
- 上下分区：上半部标题区 + 下半部截图区
- 留白 40-50%
- 无顶部角标（如"纯干货"）
- 无价值修饰词标签（如"必收藏"）
```

### 双品牌布局

支持双品牌组合（如 Obsidian + Gemini）：

```css
/* 左上角 - 主品牌 */
.brand-left {
  position: absolute;
  top: 60px;
  left: 60px;
  display: flex;
  align-items: center;
  gap: 12px;
}

.brand-left .logo {
  width: 48px;
  height: 48px;
}

.brand-left .name {
  font-size: 28px;
  font-weight: 500;
  color: #333;
}

/* 右上角 - 辅助品牌/工具 Icon */
.brand-right {
  position: absolute;
  top: 60px;
  right: 60px;
}

.brand-right .icon {
  width: 56px;
  height: 56px;
}
```

布局示例：
```
┌─────────────────────────────┐
│ [Logo] Obsidian      [Icon] │  ← 双品牌区
│                             │
│    黑色大标题                │  ← 标题区
│    蓝色/紫色关键词强调        │
│                             │
│  ┌─────────────────────┐    │
│  │                     │    │  ← 截图区
│  │   3D Mockup 截图    │    │
│  │                     │    │
│  └─────────────────────┘    │
└─────────────────────────────┘
```

### 爆款封面布局 (High CTR Layouts)

基于实际数据复盘，以下三种布局点击率最高：

#### 1. 极简科技风 (The Obsidian Style)
**适用**：版本更新、单一工具详解
**特征**：
- 背景：浅灰 #F5F5F7
- 视觉重心：超大 Logo + 设备截图（阴影 0 30px 60px rgba(0,0,0,0.25)）
- 标题：黑色大标题 + 紫色关键词 (#7C4DFF)
- 布局代码参考：
```css
.layout-obsidian {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding-top: 140px;
}
.screenshot-hero {
  max-width: 90%;
  border-radius: 16px;
  transform: translateY(20px);
}
```

#### 2. 痛点对比风 (The "VS" Style)
**适用**：解决方案、平替推荐
**特征**：
- 布局：左右或上下分割
- 视觉：左侧（灰色/黑白）"问题状态" vs 右侧（亮色/高光）"解决状态"
- 元素：中间显著的 "VS" 或 箭头
- 标题：痛点问句（用不了？慢？）
- 布局代码参考：
```css
.layout-vs {
  display: flex;
  flex-direction: row; /* 或 column */
  gap: 20px;
}
.state-bad { filter: grayscale(100%); opacity: 0.8; }
.state-good { box-shadow: 0 0 40px rgba(124, 77, 255, 0.3); }
```

#### 3. 工具集合风 (The Dock Style)
**适用**：工具合集、生态推荐
**特征**：
- 视觉重心：一组悬浮的圆角图标 (App Icons)
- 动效：图标轻微上下浮动
- 背景：玻璃拟态 (Glassmorphism) 或 噪点纹理
- 标题：数字强调（"5款"、"10倍"）
- 布局代码参考：
```css
.icon-dock {
  display: flex;
  gap: 40px;
  background: rgba(255,255,255,0.5);
  backdrop-filter: blur(20px);
  padding: 40px;
  border-radius: 40px;
}
```

### 标题

```css
.main-title {
  font-size: 92px;       /* 大字 */
  font-weight: 900;
  text-align: center;    /* 居中 */
  line-height: 1.25;
}

/* 关键词用「」引号 + 紫色强调 */
.quote-emphasis {
  color: #7C4DFF;
}

.sub-title {
  font-size: 36px;
  color: #444444;        /* 加深对比度 */
  text-align: center;
}
```

### 封面内容规则（防低 CTR）

基于历史数据复盘，以下规则用于避免封面在发现页瀑布流中被用户忽略：

| 规则 | 说明 | 反面案例 |
|------|------|----------|
| **必须有视觉锚点** | 封面至少包含一个具体元素：工具界面截图、品牌 Logo、before/after 对比图、彩色图标阵列。纯文字+抽象示意图在 0.5 秒内传达不了信息 | 「Obsidian自动变聪明」：Bot.A/B/C 抽象方块，零视觉冲击 |
| **封面文案避免英文技术术语** | 瀑布流用户看不懂 VAULT HEARTBEAT RUNNING、Markdown vs HTML 这类术语。只允许品牌名英文（Obsidian、Gemini、Claude） | 「AI记住一切」：CLAUDE.md + logs/chats/ 目录名像开发文档 |
| **封面主标题字号 ≥ 92px** | 在手机瀑布流缩略图中，小于 92px 的标题几乎不可读 | 「Kami好内容配好纸」：信息密度为零，看不出讲什么工具 |
| **信息密度 > 纯美感** | 封面的目的是让人点进来，不是做艺术品。优先传达「这篇讲什么工具 + 能解决什么问题」 | 暖色诗集风封面虽然优雅，但在效率工具赛道里 CTR 极低 |

### 截图区域

```
- 优先使用用户提供的真实截图
- 圆角 24px
- 淡灰色背景 #F8F9FA
- 细边框 1px #EAEAEA
```

### 底部水印

```
- 简洁文字：关注「你的账号名」
- 不使用 emoji（或仅在品牌名前使用）
- 居中显示
```

---

## 正文规范 (Content)

> 正文页承载具体内容，可以有更高的信息密度。

### 页眉

```css
.header {
  display: flex;
  align-items: center;
  gap: 20px;
  margin-bottom: 48px;
  padding-bottom: 32px;
  border-bottom: 2px solid #EEEEEE;
}

.page-num {
  font-size: 24px;
  color: #2979FF;
  font-weight: 600;
}

.section-title {
  font-size: 42px;
  font-weight: 600;
}
```

格式示例：`02 | 核心功能介绍`

### 页脚

> **默认不启用。** 卡片页脚仅在特殊需求时添加，常规内容卡片不应包含页脚。

如需使用：

```css
.footer {
  position: absolute;
  bottom: 60px;
  left: 0;
  right: 0;
  text-align: center;
  font-size: 24px;
  color: #AAAAAA;
}
```

### 步骤编号

如果是分步骤内容，使用圆形数字徽章：

```css
.step-number {
  width: 56px;
  height: 56px;
  background: #7C4DFF;  /* 品牌紫 */
  color: white;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 28px;
  font-weight: 600;
}
```

### 信息密度

```
- 留白 30-40%（比封面更紧凑）
- 每页 3-5 个要点
- 保持清晰的视觉层次
```
