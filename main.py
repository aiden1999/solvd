import sys

from PyQt6.QtWidgets import QApplication

import solvd.app

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = solvd.app.App()
    window.show()
    sys.exit(app.exec_())
