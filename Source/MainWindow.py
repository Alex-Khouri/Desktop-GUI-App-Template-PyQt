from PyQt6.QtCore import QRunnable, QThreadPool, QObject, pyqtSignal, pyqtSlot
from PyQt6.QtWidgets import *

from Globals import *
from Worker import *

class MainWindow(QMainWindow):
	def __init__(self):
		super().__init__()
		super().setWindowTitle(WINDOW_TITLE)
		super().resize(WINDOW_WIDTH, WINDOW_HEIGHT)
		# Initialise multi-threading components
		self.threadpool = QThreadPool()
		# Create containers
		self.__page_container = QStackedWidget()
		self.__main_page = QWidget()
		# Create layouts
		self.__main_layout = QGridLayout()
		self.__main_button_layout = QGridLayout()
		# Create elements
		self.__input_label = QLabel("Input:")
		self.__output_label = QLabel("Output:")
		self.__input_area = QPlainTextEdit()
		self.__output_area = QPlainTextEdit()
		self.__start_button = QPushButton("Start")
		self.__cancel_button = QPushButton("Cancel")
		# Configure elements
		self.__output_area.setReadOnly(True)
		# Add elements to layouts
		self.__main_button_layout.addWidget(self.__start_button, 	0, 0, 1, 1)
		self.__main_button_layout.addWidget(self.__cancel_button,	0, 1, 1, 1)
		self.__main_layout.addWidget(self.__input_label,			0, 0, 1, 1)
		self.__main_layout.addWidget(self.__output_label,			3, 0, 1, 1)
		self.__main_layout.addWidget(self.__input_area, 			1, 0, 1, 1)
		self.__main_layout.addWidget(self.__output_area,			4, 0, 1, 1)
		self.__page_container.addWidget(self.__main_page)
		# Add child layouts to parent layouts
		self.__main_layout.addLayout(self.__main_button_layout,		2, 0, 1, 1)
		# Assign layouts to containers
		self.__main_page.setLayout(self.__main_layout)
		# Add containers to window
		self.setCentralWidget(self.__page_container)

	def triggerTextProcessing(self):
		self.inputText = ""	# TODO: Retrieve text from input widget element
		worker = Worker(self.processText, self.inputText)
		self.threadpool.start(worker)
		worker.signals.result.connect(self.updateOutputDisplay)
		worker.run()