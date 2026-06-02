#!/usr/bin/env python3
"""
Playwright 批量截图脚本
将 HTML 文件转换为 PNG 图片 (1080x1440)
使用本地 HTTP 服务器解决 file:// 协议路径问题
"""

import asyncio
import sys
import socket
import http.server
import socketserver
import threading
import os
from pathlib import Path

# Fix: Allow port reuse to avoid "Address already in use" errors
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
        pass  # Suppress logging


async def screenshot_html(html_path: Path, output_path: Path) -> bool:
    """截图单个 HTML 文件，通过本地 HTTP 服务器"""
    # Start local server
    handler = QuietHandler
    httpd = socketserver.TCPServer(("", PORT), handler)
    server_thread = threading.Thread(target=httpd.serve_forever)
    server_thread.daemon = True
    server_thread.start()

    try:
        # Use relative path from html_dir as URL
        html_dir = html_path.parent
        rel_path = html_path.relative_to(html_dir)
        url = f"http://localhost:{PORT}/{rel_path}"

        async with async_playwright() as p:
            browser = await p.chromium.launch()
            page = await browser.new_page(viewport={"width": 1080, "height": 1440})

            try:
                await page.goto(url)
                await page.wait_for_load_state("networkidle")
                await asyncio.sleep(1)  # Extra wait for images
                await page.screenshot(path=str(output_path), type="png")
                print(f"✅ {html_path.name} → {output_path.name}")
                return True
            except Exception as e:
                print(f"❌ {html_path.name} 失败: {e}")
                return False
            finally:
                await browser.close()
    finally:
        httpd.shutdown()
        httpd.server_close()


async def batch_screenshot(html_dir: Path, output_dir: Path) -> None:
    """批量截图目录中的所有 HTML 文件"""
    html_files = sorted(html_dir.glob("*.html"))

    if not html_files:
        print(f"⚠️ 目录 {html_dir} 中没有找到 HTML 文件")
        return

    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"📸 开始批量截图: {len(html_files)} 个文件")
    print(f"📁 输出目录: {output_dir}")
    print("-" * 40)

    # Save original cwd and switch to html_dir for the server
    original_cwd = os.getcwd()
    os.chdir(str(html_dir))

    # Start local server once for all files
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

    print("-" * 40)
    print(f"✨ 完成: {success_count}/{len(html_files)} 个文件成功")


def main():
    if len(sys.argv) < 2:
        print("用法:")
        print("  python screenshot.py <html_file>              # 单个文件")
        print("  python screenshot.py <html_dir> [output_dir]  # 批量处理")
        print("")
        print("示例:")
        print("  python screenshot.py card.html")
        print("  python screenshot.py ./html_cards ./output")
        sys.exit(1)

    input_path = Path(sys.argv[1])

    if input_path.is_file():
        output_path = input_path.with_suffix(".png")
        if len(sys.argv) >= 3:
            output_path = Path(sys.argv[2])
        asyncio.run(screenshot_html(input_path, output_path))

    elif input_path.is_dir():
        output_dir = input_path if len(sys.argv) < 3 else Path(sys.argv[2])
        asyncio.run(batch_screenshot(input_path, output_dir))

    else:
        print(f"❌ 路径不存在: {input_path}")
        sys.exit(1)


if __name__ == "__main__":
    main()
