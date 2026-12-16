PIXEL-PETT v1.9 原始代码备份
双击根目录 PIXEL-PETT-v1.9.html 运行。该文件为原始完整源码，包含内嵌资源。
src 按原顺序拆分样式和脚本。运行 python3 restore.py 将校验原始哈希并生成 restored.html。
update19.py 为历史升级脚本，未包含最后的提前回家修正，直接运行会覆盖同名文件。请用 restore.py 还原最终版。
smoke.py 为原测试脚本，依赖 Python Playwright 和 /tmp/chromium。testdeps 保存依赖清单，未打包第三方运行环境。
history 为早期版本及辅助代码。SHA256SUMS 为文件校验清单。不含玩家本地存档。
