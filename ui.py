"""Qt windows and dialogs."""
from PyQt5.QtCore import Qt, QRect
from PyQt5.QtGui import QFont, QPixmap, QRegion
from PyQt5.QtWidgets import (
    QAbstractItemView, QDialog, QFormLayout, QFrame, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QListWidget, QListWidgetItem, QMessageBox, QPushButton,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget,
)

import database
import excel_backup
from paths import resource_path


# ---------------- افزودن رده سنی (کوچک) ----------------
class AddCategoryDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("افزودن رده سنی")
        self.setFixedSize(320, 180)

        layout = QVBoxLayout(self)

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("رده سنی")

        self.weight_input = QLineEdit()
        self.weight_input.setPlaceholderText("دسته وزنی")

        btn = QPushButton("ذخیره")
        btn.clicked.connect(self.save)

        layout.addWidget(self.name_input)
        layout.addWidget(self.weight_input)
        layout.addWidget(btn)

    def save(self):
        if self.name_input.text() and self.weight_input.text():
            database.add_category(
                self.name_input.text(),
                self.weight_input.text()
            )
            self.accept()

# ---------------- صفحه فول اسکرین رده سنی ----------------
class CategoryPage(QWidget):
    def __init__(self, category_id, name, weight):
        super().__init__()
        self.category_id = category_id
        self.setLayoutDirection(Qt.RightToLeft)
        self.showFullScreen()
        self.db_columns = [
            "lottery",
            "fullname",
            "club",
            "city",
            "weight",
            "lift1",
            "lift2",
            "lift3",
            "result"
        ]


        root = QVBoxLayout(self)
        root.setContentsMargins(40, 30, 40, 30)
        root.setSpacing(20)

        # ================= HEADER =================
        header = QHBoxLayout()
        header.setSpacing(40)
                
        def circular_logo(path):
            lbl = QLabel()
            size = 200
            lbl.setFixedSize(size, size)

            pix = QPixmap(resource_path(path)).scaled(
                size, size,
                Qt.KeepAspectRatioByExpanding,
                Qt.SmoothTransformation
            )

            mask = QRegion(QRect(0, 0, size, size), QRegion.Ellipse)
            lbl.setMask(mask)
            lbl.setPixmap(pix)
            lbl.setAlignment(Qt.AlignCenter)
            return lbl

        logo_right = circular_logo("assets/logo_right.png")
        logo_left = circular_logo("assets/logo_left.png")

        title = QLabel(
            "هیئت بدنسازی و پرورش اندام شهرستان سبزوار\n"
            "انجمن پاورلیفتینگ"
        )
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""
            font-family: 'Segoe UI';
            font-size:40px;
            font-weight:800;
            line-height:1.8;
            color:#111827;
        """)

        header.addWidget(logo_right)
        header.addStretch()
        header.addWidget(title)
        header.addStretch()
        header.addWidget(logo_left)

        root.addLayout(header)

        # ================= INFO BAR =================
        info = QLabel(f"رده سنی: {name}    |    دسته وزنی: {weight}")
        info.setAlignment(Qt.AlignCenter)
        info.setStyleSheet("""
            background:#F9FAFB;
            padding:18px;
            border-radius:10px;
            font-family:'Segoe UI';
            font-size:20px;
            font-weight:600;
            color:#111827;
            border:1px solid #E5E7EB;
        """)
        root.addWidget(info)

        # ================= TABLE =================
        table_card = QFrame()
        table_card.setStyleSheet("""
            QFrame {
                background:white;
                border-radius:14px;
                border:1px solid #E5E7EB;
            }
        """)
        table_layout = QVBoxLayout(table_card)
        table_layout.setContentsMargins(14, 14, 14, 14)

        self.table = QTableWidget()
        self.table.setLayoutDirection(Qt.RightToLeft)
        self.table.setColumnCount(9)
        self.table.setHorizontalHeaderLabels([
            "قرعه",
            "نام و نام خانوادگی",
            "نام باشگاه",
            "شهر",
            "وزن",
            "حرکت اول",
            "حرکت دوم",
            "حرکت سوم",
            "نتیجه"
        ])

        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        self.table.setAlternatingRowColors(True)
        self.table.verticalHeader().setDefaultSectionSize(48)

        self.table.setEditTriggers(
            QAbstractItemView.DoubleClicked |
            QAbstractItemView.SelectedClicked
        )

        self.table.setStyleSheet("""
            QTableWidget {
                font-family:'Segoe UI';
                font-size:22px;
                gridline-color:#E5E7EB;
                selection-background-color:#E0E7FF;
            }
            QHeaderView::section {
                background:#020617;
                color:white;
                padding:12px;
                font-size:19px;
                font-weight:700;
                border:none;
            }
            QTableWidget::item {
                padding:10px;
                text-align:center;
            }
        """)
        self.table.itemChanged.connect(self.inline_edit_save)


        table_layout.addWidget(self.table)
        root.addWidget(table_card, 1)

        # ================= ACTION BAR =================
        action_bar = QHBoxLayout()
        action_bar.setSpacing(14)

        btn_add = QPushButton("➕ ثبت نام")
        btn_add.clicked.connect(self.open_register)

        btn_refresh = QPushButton("🔄 بروزرسانی")
        btn_refresh.clicked.connect(self.load_athletes)

        for btn in (btn_add, btn_refresh):
            btn.setFixedHeight(44)
            btn.setStyleSheet("""
                QPushButton {
                    background:#111827;
                    color:white;
                    border-radius:12px;
                    padding:0 26px;
                    font-family:'Segoe UI';
                    font-size:17px;
                    font-weight:600;
                }
                QPushButton:hover {
                    background:#1F2937;
                }
            """)

        action_bar.addStretch()
        action_bar.addWidget(btn_add)
        action_bar.addWidget(btn_refresh)

        root.addLayout(action_bar)

        self.load_athletes()
    
    def open_register(self):
        dlg = RegisterAthleteDialog(self.category_id, self.load_athletes)
        dlg.exec_()

                
    def inline_edit_save(self, item: QTableWidgetItem):
        athlete_id = item.data(Qt.UserRole)
        if not athlete_id:
            return

        column = item.column()
        if column >= len(self.db_columns):
            return

        field = self.db_columns[column]
        value = item.text() if item.text() else ""

        database.update_athlete_field(athlete_id, field, value)

    # ================= DATA =================
    def load_athletes(self):
        self.table.blockSignals(True)
        self.table.setRowCount(0)

        for athlete in database.get_athletes(self.category_id):

            athlete_id = athlete[0]      # ✅ این خط خیلی مهمه
            row_data = athlete[1:]

            row = self.table.rowCount()
            self.table.insertRow(row)

            for col, value in enumerate(row_data):
                item = QTableWidgetItem(value or "")
                item.setFlags(item.flags() | Qt.ItemIsEditable)

                item.setData(Qt.UserRole, athlete_id)
                item.setTextAlignment(Qt.AlignCenter)
                self.table.setItem(row, col, item)

        self.table.blockSignals(False)

# ---------------- ثبت نام ورزشکار ----------------
class RegisterAthleteDialog(QDialog):
    def __init__(self, category_id, refresh_callback):
        super().__init__()
        self.category_id = category_id
        self.refresh_callback = refresh_callback

        self.setWindowTitle("ثبت نام ورزشکار")
        self.setFixedSize(400, 500)

        layout = QFormLayout(self)

        self.inputs = {}
        fields = [
            "قرعه", "نام و نام خانوادگی", "نام باشگاه", "شهر",
            "وزن", "حرکت اول", "حرکت دوم", "حرکت سوم", "نتیجه"
        ]

        for field in fields:
            line = QLineEdit()
            layout.addRow(field, line)
            self.inputs[field] = line

        btn = QPushButton("ثبت")
        btn.clicked.connect(self.save)
        layout.addWidget(btn)

    def save(self):
        data = [self.inputs[f].text() for f in self.inputs]
        database.add_athlete(self.category_id, data)
        self.refresh_callback()
        self.accept()

# ---------------- صفحه اصلی ----------------
class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("سیستم مدیریت مسابقات")
        self.resize(900, 600)

        layout = QVBoxLayout(self)

        btn_layout = QHBoxLayout()

        btn_backup = QPushButton("بکاپ اکسل")
        btn_backup.clicked.connect(self.backup)

        btn_restore = QPushButton("ریکاوری بکاپ")
        btn_restore.clicked.connect(self.restore)

        btn_add = QPushButton("افزودن رده سنی")
        btn_add.clicked.connect(self.add_category)

        for btn in (btn_backup, btn_restore, btn_add):
            btn.setMinimumHeight(45)

        btn_layout.addWidget(btn_backup)
        btn_layout.addWidget(btn_restore)
        btn_layout.addWidget(btn_add)

        self.list_widget = QListWidget()
        self.list_widget.setFont(QFont("Arial", 14))
        self.list_widget.itemClicked.connect(self.open_category)

        layout.addLayout(btn_layout)
        layout.addWidget(self.list_widget)

        self.load_categories()

    def load_categories(self):
        self.list_widget.clear()
        for cid, name, weight in database.get_categories():
            item = QListWidgetItem(f"{name} | {weight}")
            item.setData(Qt.UserRole, (cid, name, weight))
            self.list_widget.addItem(item)

    def add_category(self):
        dlg = AddCategoryDialog()
        if dlg.exec_():
            self.load_categories()

    def open_category(self, item):
        cid, name, weight = item.data(Qt.UserRole)
        self.page = CategoryPage(cid, name, weight)
        self.page.show()


    def backup(self):
        try:
            excel_backup.backup()
        except Exception as e:
            QMessageBox.warning(self, "خطا", str(e))
            return
        QMessageBox.information(self, "بکاپ", f"بکاپ ذخیره شد:\n{excel_backup.BACKUP_PATH}")

    def restore(self):
        reply = QMessageBox.question(
            self, "ریکاوری", "اطلاعات فعلی با بکاپ جایگزین شود؟",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply != QMessageBox.Yes:
            return
        try:
            excel_backup.restore()
        except Exception as e:
            QMessageBox.warning(self, "خطا", str(e))
            return
        self.load_categories()
