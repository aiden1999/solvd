"""GUI for the landing page."""

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QFrame,
    QGridLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

import solvd.sudoku.ui.configure_sudoku as sudoku_cfg


class App(QMainWindow):
    def __init__(self):
        super().__init__()

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        self.containing_frame = QFrame()

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.containing_frame)
        main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.central_widget.setLayout(main_layout)

        self.choose_puzzle_page = ChoosePuzzleFrame(self)
        self.configure_sudoku_page = sudoku_cfg.ConfigureSudokuFrame(self)
        self.configure_water_sort_page = ConfigureWaterSortFrame()
        self.configure_nonogram_page = ConfigureNonogramFrame()
        self.configure_rubiks_cube_page = ConfigureRubiksCubeFrame()

        self.show_page(self.choose_puzzle_page, "none")
        self.change_title("Select your puzzle")

    def show_page(self, page_to_show, page_to_hide):
        if page_to_hide != "note":
            page_to_hide.hide()

        layout = QVBoxLayout()
        layout.addWidget(page_to_show)
        self.containing_frame.setLayout(layout)
        page_to_show.show()

    def change_title(self, title):
        self.setWindowTitle(f"Solvd - {title}")


class ChoosePuzzleFrame(QWidget):
    def __init__(self, app_window: App):
        super().__init__()
        self.containing_frame = app_window.containing_frame
        self.app_window = app_window
        layout = QGridLayout()
        self.setLayout(layout)
        solve_sudoku_button = QPushButton("Solve Sudoku")
        solve_sudoku_button.clicked.connect(
            lambda: self.selected_puzzle(
                "Sudoku", self.app_window.configure_sudoku_page
            )
        )
        layout.addWidget(solve_sudoku_button, 0, 0)
        solve_water_sort_button = QPushButton("Solve Water Sort")
        solve_water_sort_button.clicked.connect(
            lambda: self.selected_puzzle(
                "Water Sort", self.app_window.configure_water_sort_page
            )
        )
        layout.addWidget(solve_water_sort_button, 1, 0)
        solve_nonogram_button = QPushButton("Solve Nonogram")
        solve_nonogram_button.clicked.connect(
            lambda: self.selected_puzzle(
                "Nonogram", self.app_window.configure_nonogram_page
            )
        )
        layout.addWidget(solve_nonogram_button, 2, 0)
        solve_rubiks_cube_button = QPushButton("Solve Rubik's Cube")
        solve_rubiks_cube_button.clicked.connect(
            lambda: self.selected_puzzle(
                "Rubik's Cube", self.app_window.configure_rubiks_cube_page
            )
        )
        layout.addWidget(solve_rubiks_cube_button, 3, 0)

    def selected_puzzle(self, puzzle_type: str, config_page: QWidget):
        self.app_window.show_page(
            config_page, self.app_window.choose_puzzle_page
        )
        self.app_window.change_title(f"Configure {puzzle_type}")


class ConfigureWaterSortFrame(QWidget):
    def __init__(self):
        super().__init__()
        layout = QGridLayout()
        self.setLayout(layout)
        label = QLabel("water sort config")
        layout.addWidget(label, 0, 0)


class ConfigureNonogramFrame(QWidget):
    def __init__(self):
        super().__init__()
        layout = QGridLayout()
        self.setLayout(layout)
        label = QLabel("nonogram config")
        layout.addWidget(label, 0, 0)


class ConfigureRubiksCubeFrame(QWidget):
    def __init__(self):
        super().__init__()
        layout = QGridLayout()
        self.setLayout(layout)
        label = QLabel("rubik's cube config")
        layout.addWidget(label, 0, 0)
