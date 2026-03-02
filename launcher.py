"""
launcher.py — 启动器
双击 .exe 后执行此脚本：启动 Flask 服务并自动打开浏览器
"""

import os
import sys
import socket
import threading
import webbrowser
import time

# 确保工作目录正确（PyInstaller 打包后需要）
if getattr(sys, 'frozen', False):
    # 打包后的 exe 运行
    BASE_DIR = sys._MEIPASS
    os.chdir(BASE_DIR)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    os.chdir(BASE_DIR)

# 导入 Flask app
from app import app


def find_free_port():
    """找一个可用端口"""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(('', 0))
        return s.getsockname()[1]


def open_browser(port):
    """等待服务启动后打开浏览器"""
    url = f'http://localhost:{port}'
    # 等待服务就绪
    for _ in range(30):
        time.sleep(0.5)
        try:
            with socket.create_connection(('localhost', port), timeout=1):
                break
        except OSError:
            continue
    webbrowser.open(url)


def main():
    port = 5000

    # 如果 5000 被占用，换一个端口
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind(('localhost', port))
    except OSError:
        port = find_free_port()

    print(f'="=' * 20)
    print(f'  电信科协排版校对助手')
    print(f'  正在启动，浏览器将自动打开...')
    print(f'  地址: http://localhost:{port}')
    print(f'  关闭此窗口即可退出程序')
    print(f'="=' * 20)

    # 在后台线程中打开浏览器
    threading.Thread(target=open_browser, args=(port,), daemon=True).start()

    # 启动 Flask（关闭 debug 模式，避免 reloader 问题）
    app.run(host='127.0.0.1', port=port, debug=False, use_reloader=False)


if __name__ == '__main__':
    main()
