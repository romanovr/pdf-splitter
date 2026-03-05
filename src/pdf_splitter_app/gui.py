from __future__ import annotations

import sys
from pathlib import Path

from PySide6.QtWidgets import (
    QApplication,
    QFileDialog,
    QGridLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QWidget,
)

from .core import PdfSplitError, split_pdf_into_two_page_chunks


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("PDF Splitter - 2 Page Chunks")
        self.resize(720, 180)

        central = QWidget(self)
        self.setCentralWidget(central)

        layout = QGridLayout()
        central.setLayout(layout)

        self.input_edit = QLineEdit()
        self.output_edit = QLineEdit()

        input_button = QPushButton("Browse...")
        output_button = QPushButton("Browse...")
        run_button = QPushButton("Split PDF")

        input_button.clicked.connect(self._pick_input)
        output_button.clicked.connect(self._pick_output)
        run_button.clicked.connect(self._run_split)

        layout.addWidget(QLabel("Input PDF:"), 0, 0)
        layout.addWidget(self.input_edit, 0, 1)
        layout.addWidget(input_button, 0, 2)

        layout.addWidget(QLabel("Output Folder:"), 1, 0)
        layout.addWidget(self.output_edit, 1, 1)
        layout.addWidget(output_button, 1, 2)

        layout.addWidget(run_button, 2, 1)

    def _pick_input(self) -> None:
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select PDF file",
            "",
            "PDF Files (*.pdf)",
        )
        if file_path:
            self.input_edit.setText(file_path)

    def _pick_output(self) -> None:
        dir_path = QFileDialog.getExistingDirectory(self, "Select output folder")
        if dir_path:
            self.output_edit.setText(dir_path)

    def _run_split(self) -> None:
        source = Path(self.input_edit.text().strip())
        output = Path(self.output_edit.text().strip())

        if not source or not output:
            QMessageBox.warning(self, "Missing data", "Select input PDF and output folder.")
            return

        try:
            count = split_pdf_into_two_page_chunks(source, output)
        except PdfSplitError as exc:
            QMessageBox.critical(self, "Split failed", str(exc))
            return

        QMessageBox.information(self, "Done", f"Created {count} chunk file(s).")


def run_app() -> None:
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
