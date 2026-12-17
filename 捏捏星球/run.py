# -*- coding: utf-8 -*-
"""电子捏捏网页启动器：双击运行，或执行 python run.py。"""
import http.server
import socketserver
import threading
import webbrowser
import os

# 切换到脚本所在目录，保证能找到 index.html
os.chdir(os.path.dirname(os.path.abspath(__file__)))

PORT = None
httpd = None
for port in range(8000, 8010):
    try:
        httpd = socketserver.TCPServer(("127.0.0.1", port), http.server.SimpleHTTPRequestHandler)
        PORT = port
        break
    except OSError:
        continue

if httpd is None:
    raise SystemExit("8000-8009 端口都被占用了，请关闭其他程序后重试。")

url = "http://localhost:%d/index.html" % PORT
print("电子捏捏网页已启动：", url)
print("在浏览器里操作；关闭窗口或按 Ctrl+C 停止服务。")
threading.Timer(0.8, lambda: webbrowser.open(url)).start()

try:
    httpd.serve_forever()
except KeyboardInterrupt:
    print("\n已停止。")
finally:
    httpd.server_close()
