#!/usr/bin/env python3
"""Application entry point."""
import sys

from PyQt5.QtWidgets import QApplication

import database
from ui import MainWindow


def main():
    database.create_tables()
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
