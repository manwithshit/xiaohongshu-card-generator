---
name: xiaohongshu-card-generator
description: 小红书竖版教程系列图生成 Skill (3:4 比例)，使用 HTML/CSS + Playwright 自动生成高质量卡片
---

# 小红书竖版卡片生成 Skill

## 使用方法

```
/xhs-big-cards                    # 读取当前草稿，规划并生成卡片
/xhs-big-cards [正文文件路径]      # 指定草稿文件
```

---

## 核心能力

> **使用 HTML/CSS + Playwright 生成信息密度高的竖版卡片系列**

- **尺寸**: 3:4 竖版 (1080×1440)
- **风格**: 白底极简、信息卡片（浅灰 #F5F5F7 背景 + 白色卡片）
- **适用**: 多图教程、功能列表、步骤演示、Skill 推荐

---

## 执行步骤

1. 分析内容，规划卡片序列
2. 加载设计规范：读取 `references/design-specs.md`（白底极简风格）
3. 参考模板库：读取 `references/card-templates.md`
4. 参考已有的高赞白色科技风封面 HTML 作为风格参考（如有）
5. 为每张卡片生成 HTML 文件（封面使用 card-templates.md 中的封面模板 A/B）
6. 运行 Playwright 截图脚本 `scripts/screenshot.py` 生成 PNG
7. 输出生成的图片列表

---

## 目录结构

```
xiaohongshu-card-generator/
├── SKILL.md                      # 入口文件（本文件）
├── references/
│   ├── design-specs.md           # 设计规范（配色/字体/间距/组件）
│   └── card-templates.md         # HTML 模板库（封面/内容/列表/对比/结尾）
├── scripts/
│   └── screenshot.py             # Playwright 批量截图脚本
└── examples/                     # 示例输出（可选）
```

## 相关文档

- 设计规范：`references/design-specs.md`
- 模板库：`references/card-templates.md`
- 截图脚本：`scripts/screenshot.py`
