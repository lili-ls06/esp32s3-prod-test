# -*- coding: utf-8 -*-
"""
正点原子 DNESP32S3 工程编译/烧录包装脚本（IDF 5.5.4）

用法：
    python build_project.py 01_led                  # 只编译
    python build_project.py 10_spilcd fullclean build
    python build_project.py 01_led -p COM5 flash monitor

说明：
- 必须从 ASCII 路径编译，项目目录不要带中文；
- 不设置 PYTHONUTF8，避免 IDF 工具链在 Windows 下编码报错；
- 首次编译较慢，之后走 ninja 增量。
"""
import os
import subprocess
import sys

IDF_PATH = r"D:/esp32/v5.5.4/esp-idf"
IDF_TOOLS = r"C:/Espressif/tools"
PYTHON = r"C:/Espressif/tools/python/v5.5.4/venv/Scripts/python.exe"
BASE = os.path.dirname(os.path.abspath(__file__))

if len(sys.argv) < 2:
    print("用法: python build_project.py <工程目录名> [idf.py 子命令...]")
    sys.exit(1)

project_name = sys.argv[1]
project_dir = os.path.join(BASE, project_name)
if not os.path.isdir(project_dir):
    print("找不到工程目录:", project_dir)
    sys.exit(1)

idf_args = sys.argv[2:] or ["build"]

env = dict(os.environ)
for k in ["MSYSTEM", "MSYS", "MINGW_PREFIX", "MINGW_CHOST",
          "MINGW_PACKAGE_PREFIX", "EXEPATH", "PYTHONUTF8"]:
    env.pop(k, None)

env["IDF_PATH"] = IDF_PATH
env["IDF_TOOLS_PATH"] = IDF_TOOLS
env["IDF_PYTHON_ENV_PATH"] = os.path.join(IDF_TOOLS, "python", "v5.5.4", "venv")
env["PATH"] = ";".join([
    os.path.join(IDF_TOOLS, "python", "v5.5.4", "venv", "Scripts"),
    os.path.join(IDF_TOOLS, "ninja", "1.12.1"),
    os.path.join(IDF_TOOLS, "cmake", "3.30.2", "bin"),
    os.path.join(IDF_TOOLS, "ccache", "4.12.1", "ccache-4.12.1-windows-x86_64"),
    os.path.join(IDF_TOOLS, "xtensa-esp-elf", "esp-14.2.0_20260121", "xtensa-esp-elf", "bin"),
    env.get("PATH", ""),
])

cmd = [PYTHON, os.path.join(IDF_PATH, "tools", "idf.py")] + idf_args
print("项目:", project_dir)
print("命令:", " ".join(cmd))
sys.stdout.flush()
proc = subprocess.run(cmd, cwd=project_dir, env=env)
print("\n=== idf.py 退出码: %d ===" % proc.returncode)
sys.exit(proc.returncode)
