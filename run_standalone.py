"""独立启动入口，供 PyInstaller 打包使用。"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from pdf_gui.main import main

if __name__ == "__main__":
    main()
