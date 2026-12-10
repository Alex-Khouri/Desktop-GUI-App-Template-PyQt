from PyQt6.QtCore import *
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
		# Create containers
		self.__main_container = QWidget()
		self.__main_banner_container = QWidget()
		self.__page_container = QStackedWidget()
		self.__home_page = QWidget()
		self.__settings_page = QWidget()
		self.__settings_left_column = QWidget()
		self.__settings_right_column = QWidget()
		# Create separators
		self.__settings_header_separator = QFrame()
		self.__settings_column_separator = QFrame()
		# Configure separators
		self.__settings_header_separator.setFrameShape(QFrame.Shape.HLine)
		self.__settings_column_separator.setFrameShape(QFrame.Shape.VLine)
		# Create layouts
		self.__main_layout = QGridLayout(self.__main_container)
		self.__main_banner_layout = QHBoxLayout(self.__main_banner_container)
		self.__home_layout = QGridLayout(self.__home_page)
		self.__home_button_layout = QGridLayout()
		self.__settings_layout = QGridLayout(self.__settings_page)
		self.__settings_left_layout = QGridLayout(self.__settings_left_column)
		self.__settings_right_layout = QGridLayout(self.__settings_right_column)
		# Configure layouts
		self.__main_banner_layout.setContentsMargins(0, 0, 0, 0)
		self.__settings_left_layout.setAlignment(
			Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
		self.__settings_right_layout.setAlignment(
			Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignRight)
		# Create GUI elements
		self.__page_selector = QComboBox()
		self.__input_label = QLabel("Input:")
		self.__output_label = QLabel("Output:")
		self.__input_text = QPlainTextEdit()
		self.__output_text = QPlainTextEdit()
		self.__start_button = QPushButton("Start")
		self.__cancel_button = QPushButton("Cancel")
		self.__clear_button = QPushButton("Clear")
		self.__settings_input_label_1 = QLabel("Setting 1:")
		self.__settings_input_label_2 = QLabel("Setting 2:")
		self.__settings_input_label_3 = QLabel("Setting 3:")
		self.__settings_input_label_4 = QLabel("Setting 4:")
		self.__settings_input_label_5 = QLabel("Setting 5:")
		self.__settings_input_label_6 = QLabel("Setting 6:")
		self.__settings_input_1 = QComboBox()
		self.__settings_input_2 = QComboBox()
		self.__settings_input_3 = QComboBox()
		self.__settings_input_4 = QComboBox()
		self.__settings_input_5 = QComboBox()
		self.__settings_input_6 = QComboBox()
		# Configure GUI elements
		self.__page_selector.addItems([
			PAGE.HOME.value,
			PAGE.SETTINGS.value
		])
		self.__page_selector.setFixedWidth(PAGE_SELECTOR_WIDTH)
		self.__output_text.setReadOnly(True)
		self.__settings_input_1.setFixedWidth(SETTINGS_DROPDOWN_WIDTH)
		self.__settings_input_2.setFixedWidth(SETTINGS_DROPDOWN_WIDTH)
		self.__settings_input_3.setFixedWidth(SETTINGS_DROPDOWN_WIDTH)
		self.__settings_input_4.setFixedWidth(SETTINGS_DROPDOWN_WIDTH)
		self.__settings_input_5.setFixedWidth(SETTINGS_DROPDOWN_WIDTH)
		self.__settings_input_6.setFixedWidth(SETTINGS_DROPDOWN_WIDTH)
		self.__settings_input_1.addItems([
			"Value 1",
			"Value 2",
			"Value 3"
		])
		self.__settings_input_2.addItems([
			"Value 1",
			"Value 2",
			"Value 3"
		])
		self.__settings_input_3.addItems([
			"Value 1",
			"Value 2",
			"Value 3"
		])
		self.__settings_input_4.addItems([
			"Value 1",
			"Value 2",
			"Value 3"
		])
		self.__settings_input_5.addItems([
			"Value 1",
			"Value 2",
			"Value 3"
		])
		self.__settings_input_6.addItems([
			"Value 1",
			"Value 2",
			"Value 3"
		])
		# Connect GUI element signals
		self.__page_selector.currentTextChanged.connect(self.selectPage)
		self.__start_button.clicked.connect(self.startProcessing)
		self.__cancel_button.clicked.connect(self.cancelProcessing)
		self.__clear_button.clicked.connect(self.clearAllText)
		self.__input_text.textChanged.connect(self.refreshDisplay)
		# Add elements to layouts
		self.__main_layout.addWidget(self.__main_banner_container, 					0, 0, 1, 1)
		self.__main_layout.addWidget(self.__page_container,							1, 0, 1, 1)
		##### Place other main banner items here
		self.__main_banner_layout.addStretch() # Add space between items (to place them at extremities)
		self.__main_banner_layout.addWidget(self.__page_selector)
		self.__home_layout.addWidget(self.__input_label,							0, 0, 1, 1)
		self.__home_layout.addWidget(self.__input_text, 							1, 0, 1, 1)
		self.__home_layout.addWidget(self.__output_label,							3, 0, 1, 1)
		self.__home_layout.addWidget(self.__output_text,							4, 0, 1, 1)
		self.__home_button_layout.addWidget(self.__start_button, 					0, 0, 1, 1)
		self.__home_button_layout.addWidget(self.__cancel_button,					0, 1, 1, 1)
		self.__home_button_layout.addWidget(self.__clear_button, 					0, 2, 1, 1)
		self.__settings_layout.addWidget(self.__settings_header_separator,			0, 0, 1, 3)
		self.__settings_layout.addWidget(self.__settings_left_column,				1, 0, 1, 1)
		self.__settings_layout.addWidget(self.__settings_column_separator,			1, 1, 1, 1)
		self.__settings_layout.addWidget(self.__settings_right_column,				1, 2, 1, 1)
		self.__settings_left_layout.addWidget(self.__settings_input_label_1,		0, 0, 1, 1)
		self.__settings_left_layout.addWidget(self.__settings_input_label_2,		1, 0, 1, 1)
		self.__settings_left_layout.addWidget(self.__settings_input_label_3,		2, 0, 1, 1)
		self.__settings_left_layout.addWidget(self.__settings_input_1,				0, 1, 1, 1)
		self.__settings_left_layout.addWidget(self.__settings_input_2,				1, 1, 1, 1)
		self.__settings_left_layout.addWidget(self.__settings_input_3,				2, 1, 1, 1)
		self.__settings_right_layout.addWidget(self.__settings_input_label_4,		0, 0, 1, 1)
		self.__settings_right_layout.addWidget(self.__settings_input_label_5,		1, 0, 1, 1)
		self.__settings_right_layout.addWidget(self.__settings_input_label_6,		2, 0, 1, 1)
		self.__settings_right_layout.addWidget(self.__settings_input_4,				0, 1, 1, 1)
		self.__settings_right_layout.addWidget(self.__settings_input_5,				1, 1, 1, 1)
		self.__settings_right_layout.addWidget(self.__settings_input_6,				2, 1, 1, 1)
		# Add child layouts to parent layouts
		self.__home_layout.addLayout(self.__home_button_layout,						2, 0, 1, 1)
		# Add pages to containers
		self.__page_container.addWidget(self.__home_page)
		self.__page_container.addWidget(self.__settings_page)
		# Add containers to window
		self.setCentralWidget(self.__main_container)
		# Initialise window state
		self.__page_container.setCurrentWidget(self.__home_page)
		self.__current_page = PAGE.HOME
		self.__current_state = WINDOW_STATE.RESTING
		self.refreshDisplay()

	def startProcessing(self):
		self.setState(WINDOW_STATE.RUNNING)
		inputText = self.__input_text.toPlainText()
		self.__backgroundWorker = BackgroundWorker(inputText)
		self.__backgroundWorker.signals.update.connect(self.updateOutput)
		self.__backgroundWorker.signals.finished.connect(self.finishProcessing)
		self.__threadPool.start(self.__backgroundWorker)
	
	def finishProcessing(self):
		self.setState(WINDOW_STATE.RESTING)

	def cancelProcessing(self):
		self.setState(WINDOW_STATE.RESTING)
		self.__backgroundWorker.stop()
		self.__output_text.clear()

	def clearAllText(self):
		self.__input_text.clear()
		self.__output_text.clear()

	def updateOutput(self, newOutput):
		self.__output_text.setPlainText(newOutput)

	def selectPage(self, pageName):
		try:
			self.__current_page = PAGE(pageName)
			if self.__current_page == PAGE.HOME:
				self.__page_container.setCurrentWidget(self.__home_page)
			elif self.__current_page == PAGE.SETTINGS:
				self.__page_container.setCurrentWidget(self.__settings_page)
			else:
				ERROR(f"Unsupported page selected: {pageName}")
		except ValueError:
			ERROR(f"Invalid page name provided for page selection: {pageName}")

	def setState(self, newState):
		self.__current_state = newState
		self.refreshDisplay()

	def refreshDisplay(self):
		if self.__current_state == WINDOW_STATE.RUNNING:
			self.__page_selector.setEnabled(False)
			self.__input_text.setReadOnly(True)
			self.__start_button.setEnabled(False)
			self.__cancel_button.setEnabled(True)
			self.__clear_button.setEnabled(False)
		elif self.__current_state == WINDOW_STATE.RESTING:
			input_text_is_not_empty = self.__input_text.toPlainText() != EMPTY_STRING
			output_text_is_not_empty = self.__output_text.toPlainText() != EMPTY_STRING
			self.__page_selector.setEnabled(True)
			self.__input_text.setReadOnly(False)
			self.__start_button.setEnabled(input_text_is_not_empty)
			self.__cancel_button.setEnabled(False)
			self.__clear_button.setEnabled(input_text_is_not_empty or output_text_is_not_empty)
		else:
			WARNING(f"Unsupported window state detected (during refresh): {self.__current_state}")