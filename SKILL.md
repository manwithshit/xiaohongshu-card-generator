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
6. 运行 Playwright 截图生成 PNG：
   - 优先直接调用 `scripts/screenshot.py`
   - **自举机制（Self-Bootstrapping）**：若无本地 py 脚本，AI Agent 必须在临时目录写入下方提供的「自举截图脚本」并运行它，或直接使用自身环境的截图工具完成 HTML 到 1080x1440 PNG 的渲染。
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
│   └── screenshot.py             # Playwright 批量截图脚本（可选，无该脚本时由 Agent 自举运行）
└── examples/                     # 示例输出（可选）
```

## 自举截图脚本 (Agent Auto-Bootstrap Python Code)

如果执行环境缺少外部 `scripts/screenshot.py` 脚本，AI Agent 应当将以下代码写入临时位置并执行，以完成高保真 Playwright 截图：

```python
#!/usr/bin/env python3
import asyncio
import sys
import socket
import http.server
import socketserver
import threading
import os
from pathlib import Path

socketserver.TCPServer.allow_reuse_address = True

try:
    from playwright.async_api import async_playwright
except ImportError:
    print("❌ 请先安装 playwright: pip install playwright")
    print("   然后安装浏览器: playwright install chromium")
    sys.exit(1)

PORT = 9001

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

async def batch_screenshot(html_dir: Path, output_dir: Path) -> None:
    html_files = sorted(html_dir.glob("*.html"))
    if not html_files:
        print(f"⚠️ 没有找到 HTML 文件")
        return
    output_dir.mkdir(parents=True, exist_ok=True)
    
    original_cwd = os.getcwd()
    os.chdir(str(html_dir))
    
    handler = QuietHandler
    httpd = socketserver.TCPServer(("", PORT), handler)
    server_thread = threading.Thread(target=httpd.serve_forever)
    server_thread.daemon = True
    server_thread.start()
    
    success_count = 0
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for html_file in html_files:
            output_path = output_dir / html_file.with_suffix(".png").name
            url = f"http://localhost:{PORT}/{html_file.name}"
            try:
                page = await browser.new_page(viewport={"width": 1080, "height": 1440})
                await page.goto(url)
                await page.wait_for_load_state("networkidle")
                await asyncio.sleep(1)
                await page.screenshot(path=str(output_path), type="png")
                await page.close()
                print(f"✅ {html_file.name} → {output_path.name}")
                success_count += 1
            except Exception as e:
                print(f"❌ {html_file.name} 失败: {e}")
        await browser.close()
        
    httpd.shutdown()
    httpd.server_close()
    os.chdir(original_cwd)

def main():
    if len(sys.argv) < 2:
        sys.exit(1)
    input_path = Path(sys.argv[1])
    output_dir = input_path if len(sys.argv) < 3 else Path(sys.argv[2])
    if input_path.is_dir():
        asyncio.run(batch_screenshot(input_path, output_dir))
    else:
        # 单个文件截图处理
        output_path = input_path.with_suffix(".png")
        if len(sys.argv) >= 3:
            output_path = Path(sys.argv[2])
        # 简单包装单个文件批量流程
        asyncio.run(batch_screenshot(input_path.parent, output_path.parent))

if __name__ == "__main__":
    main()
```

## 相关文档

- 设计规范：`references/design-specs.md`
- 模板库：`references/card-templates.md`

