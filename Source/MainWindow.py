from PyQt6.QtCore import QRunnable, QThreadPool, QObject, pyqtSignal, pyqtSlot
from PyQt6.QtWidgets import *

from Globals import *
from BackgroundWorker import *

class MainWindow(QMainWindow):
	def __init__(self):
		super().__init__()
		super().setWindowTitle(WINDOW_TITLE)
		super().resize(WINDOW_WIDTH, WINDOW_HEIGHT)
		# Create multi-threading components
		self.__threadPool = QThreadPool()
		# Create containers
		self.__page_container = QStackedWidget()
		self.__main_page = QWidget()
		# Create layouts
		self.__main_layout = QGridLayout()
		self.__main_button_layout = QGridLayout()
		# Create GUI elements
		self.__input_label = QLabel("Input:")
		self.__output_label = QLabel("Output:")
		self.__input_text = QPlainTextEdit()
		self.__output_text = QPlainTextEdit()
		self.__start_button = QPushButton("Start")
		self.__cancel_button = QPushButton("Cancel")
		# Configure GUI elements
		self.__output_text.setReadOnly(True)
		self.__cancel_button.setEnabled(False)
		# Connect GUI element signals
		self.__start_button.clicked.connect(self.startProcessing)
		self.__cancel_button.clicked.connect(self.cancelProcessing)
		# Add GUI elements to layouts
		self.__main_button_layout.addWidget(self.__start_button, 	0, 0, 1, 1)
		self.__main_button_layout.addWidget(self.__cancel_button,	0, 1, 1, 1)
		self.__main_layout.addWidget(self.__input_label,			0, 0, 1, 1)
		self.__main_layout.addWidget(self.__output_label,			3, 0, 1, 1)
		self.__main_layout.addWidget(self.__input_text, 			1, 0, 1, 1)
		self.__main_layout.addWidget(self.__output_text,			4, 0, 1, 1)
		# Add child layouts to parent layouts
		self.__main_layout.addLayout(self.__main_button_layout,		2, 0, 1, 1)
		# Assign layouts to containers
		self.__main_page.setLayout(self.__main_layout)
		# Add pages to containers
		self.__page_container.addWidget(self.__main_page)
		# Add containers to window
		self.setCentralWidget(self.__page_container)

	def startProcessing(self):
		self.__start_button.setEnabled(False)
		self.__cancel_button.setEnabled(True)
		inputText = self.__input_text.toPlainText()
		self.__backgroundWorker = BackgroundWorker(inputText)
		self.__backgroundWorker.signals.update.connect(self.updateOutput)
		self.__backgroundWorker.signals.finished.connect(self.finishProcessing)
		self.__threadPool.start(self.__backgroundWorker)
	
	def finishProcessing(self):
		self.__start_button.setEnabled(True)
		self.__cancel_button.setEnabled(False)

	def cancelProcessing(self):
		self.__start_button.setEnabled(True)
		self.__cancel_button.setEnabled(False)
		self.__backgroundWorker.stop()
		self.__output_text.clear()

	def updateOutput(self, newOutput):
		self.__output_text.setPlainText(newOutput)

	def refreshDisplay(self):
		# TODO: Finish this (use this to update states of all display elements)
		pass