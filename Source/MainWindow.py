from PyQt6.QtCore import QRunnable, QThreadPool, QObject, pyqtSignal, pyqtSlot
from PyQt6.QtWidgets import *

from Config import *
from Globals import *
from BackgroundWorker import *

class MainWindow(QMainWindow):
	def __init__(self):
		super().__init__()
		super().setWindowTitle(WINDOW_TITLE)
		super().resize(WINDOW_WIDTH, WINDOW_HEIGHT)
		# Create multi-threading components
		self.__threadPool = QThreadPool()
		# Create containers, banners, and pages
		self.__main_container = QWidget()
		self.__main_banner = QWidget()
		self.__page_container = QStackedWidget()
		self.__home_page = QWidget()
		self.__options_page = QWidget()
		# Create layouts
		self.__main_layout = QGridLayout()
		self.__main_banner_layout = QHBoxLayout()
		self.__home_layout = QGridLayout()
		self.__home_button_layout = QGridLayout()
		self.__options_layout = QGridLayout()
		# Create GUI elements
		self.__input_label = QLabel("Input:")
		self.__output_label = QLabel("Output:")
		self.__input_text = QPlainTextEdit()
		self.__output_text = QPlainTextEdit()
		self.__start_button = QPushButton("Start")
		self.__cancel_button = QPushButton("Cancel")
		self.__clear_button = QPushButton("Clear")
		# Configure GUI elements
		self.__output_text.setReadOnly(True)
		# Connect GUI element signals
		self.__start_button.clicked.connect(self.startProcessing)
		self.__cancel_button.clicked.connect(self.cancelProcessing)
		self.__clear_button.clicked.connect(self.clearAllText)
		self.__input_text.textChanged.connect(self.refreshDisplay)
		# Add elements to layouts
		self.__main_layout.addWidget(self.__main_banner, 			0, 0, 1, 1)
		self.__main_layout.addWidget(self.__page_container,			1, 0, 1, 1)
		self.__home_layout.addWidget(self.__input_label,			0, 0, 1, 1)
		self.__home_layout.addWidget(self.__input_text, 			1, 0, 1, 1)
		self.__home_layout.addWidget(self.__output_label,			3, 0, 1, 1)
		self.__home_layout.addWidget(self.__output_text,			4, 0, 1, 1)
		self.__home_button_layout.addWidget(self.__start_button, 	0, 0, 1, 1)
		self.__home_button_layout.addWidget(self.__cancel_button,	0, 1, 1, 1)
		self.__home_button_layout.addWidget(self.__clear_button, 	0, 2, 1, 1)
		# Add child layouts to parent layouts
		self.__home_layout.addLayout(self.__home_button_layout,		2, 0, 1, 1)
		# Assign layouts to containers
		self.__main_container.setLayout(self.__main_layout)
		self.__main_banner.setLayout(self.__main_banner_layout)
		self.__home_page.setLayout(self.__home_layout)
		self.__options_page.setLayout(self.__options_layout)
		# Add pages to containers
		self.__page_container.addWidget(self.__home_page)
		self.__page_container.addWidget(self.__options_page)
		# Add containers to window
		self.setCentralWidget(self.__main_container)
		# Initialise window state
		self.__page_container.setCurrentWidget(self.__home_page)
		self.setState(WINDOW_STATE.STOPPED)

	def startProcessing(self):
		self.setState(WINDOW_STATE.RUNNING)
		inputText = self.__input_text.toPlainText()
		self.__backgroundWorker = BackgroundWorker(inputText)
		self.__backgroundWorker.signals.update.connect(self.updateOutput)
		self.__backgroundWorker.signals.finished.connect(self.finishProcessing)
		self.__threadPool.start(self.__backgroundWorker)
	
	def finishProcessing(self):
		self.setState(WINDOW_STATE.STOPPED)

	def cancelProcessing(self):
		self.setState(WINDOW_STATE.STOPPED)
		self.__backgroundWorker.stop()
		self.__output_text.clear()

	def clearAllText(self):
		self.__input_text.clear()
		self.__output_text.clear()

	def updateOutput(self, newOutput):
		self.__output_text.setPlainText(newOutput)

	def setState(self, newState):
		self.__state = newState
		self.refreshDisplay()

	def refreshDisplay(self):
		if self.__state == WINDOW_STATE.RUNNING:
			self.__input_text.setEnabled(False)
			self.__start_button.setEnabled(False)
			self.__cancel_button.setEnabled(True)
			self.__clear_button.setEnabled(False)
		elif self.__state == WINDOW_STATE.STOPPED:
			input_text_is_not_empty = self.__input_text.toPlainText() != EMPTY_STRING
			output_text_is_not_empty = self.__output_text.toPlainText() != EMPTY_STRING
			self.__input_text.setEnabled(True)
			self.__start_button.setEnabled(input_text_is_not_empty)
			self.__cancel_button.setEnabled(False)
			self.__clear_button.setEnabled(input_text_is_not_empty or output_text_is_not_empty)
		else:
			WARNING(f"Unsupported window state detected (during refresh): {self.__state}")