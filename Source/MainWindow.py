from PyQt6.QtWidgets import *

from Globals import *

class MainWindow(QMainWindow):
	def __init__(self):
		super().__init__()
		super().setWindowTitle(WINDOW_TITLE)
		super().resize(WINDOW_WIDTH, WINDOW_HEIGHT)
		# Construct containers and layouts
		self.__stacked_widget = QStackedWidget()
		self.__main_page = QWidget()
		self.__main_layout = QGridLayout(self.__main_page)
		# Construct elements
		self.__input_label = QLabel("Input:")
		self.__output_label = QLabel("Output:")
		self.__input_area = QPlainTextEdit()
		self.__output_area = QPlainTextEdit()
		# Add elements to layout(s)
		self.__main_layout.addWidget(self.__input_label)
		self.__main_layout.addWidget(self.__output_label,	2, 0, 1, 1)
		self.__main_layout.addWidget(self.__input_area, 	1, 0, 1, 1)
		self.__main_layout.addWidget(self.__output_area,	3, 0, 1, 1)
		self.__stacked_widget.addWidget(self.__main_page)
		self.setCentralWidget(self.__stacked_widget)