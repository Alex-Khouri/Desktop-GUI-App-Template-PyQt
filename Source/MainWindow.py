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
		self.__main_banner = QWidget()
		self.__page_banner_container = QStackedWidget()
		self.__home_banner = QWidget()
		self.__settings_banner = QWidget()
		self.__main_page_container = QStackedWidget()
		self.__home_page = QWidget()
		self.__settings_page = QWidget()
		self.__settings_page_container = QStackedWidget()
		self.__settings_page1 = QWidget()
		self.__settings_page2 = QWidget()
		self.__settings_page1_left_column = QWidget()
		self.__settings_page1_right_column = QWidget()
		self.__settings_page2_left_column = QWidget()
		self.__settings_page2_right_column = QWidget()
		# Configure containers
		##### This is done because stacked widgets add whitespace around themselves
		##### when being placed inside QHBoxLayouts.
		self.__page_banner_container.setSizePolicy(
			QSizePolicy.Policy.Fixed,
			QSizePolicy.Policy.Fixed
		)
		# Create separators
		# TODO: Use a single separator object for the settings page header
		self.__settings_page1_header_separator = QFrame()
		self.__settings_page1_column_separator = QFrame()
		self.__settings_page2_header_separator = QFrame()
		self.__settings_page2_column_separator = QFrame()
		# Configure separators
		self.__settings_page1_header_separator.setFrameShape(QFrame.Shape.HLine)
		self.__settings_page1_column_separator.setFrameShape(QFrame.Shape.VLine)
		self.__settings_page2_header_separator.setFrameShape(QFrame.Shape.HLine)
		self.__settings_page2_column_separator.setFrameShape(QFrame.Shape.VLine)
		# Create layouts
		self.__main_layout = QGridLayout(self.__main_container)
		self.__main_banner_layout = QHBoxLayout(self.__main_banner)
		self.__home_banner_layout = QHBoxLayout(self.__home_banner)
		self.__settings_banner_layout = QHBoxLayout(self.__settings_banner)
		self.__home_page_layout = QGridLayout(self.__home_page)
		self.__home_button_layout = QGridLayout()
		self.__settings_page_layout = QGridLayout(self.__settings_page)
		self.__settings_page1_layout = QGridLayout(self.__settings_page1)
		self.__settings_page2_layout = QGridLayout(self.__settings_page2)
		self.__settings_page1_left_layout = QGridLayout(self.__settings_page1_left_column)
		self.__settings_page1_right_layout = QGridLayout(self.__settings_page1_right_column)
		self.__settings_page2_left_layout = QGridLayout(self.__settings_page2_left_column)
		self.__settings_page2_right_layout = QGridLayout(self.__settings_page2_right_column)
		# Configure layouts
		self.__main_banner_layout.setContentsMargins(0, 0, 0, 0)
		self.__home_banner_layout.setContentsMargins(0, 0, 0, 0)
		self.__settings_banner_layout.setContentsMargins(0, 0, 0, 0)
		self.__settings_page_layout.setContentsMargins(0, 0, 0, 0)
		self.__settings_page_layout.setAlignment(
			Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignRight)
		self.__settings_page1_left_layout.setAlignment(
			Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
		self.__settings_page1_right_layout.setAlignment(
			Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignRight)
		self.__settings_page2_left_layout.setAlignment(
			Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
		self.__settings_page2_right_layout.setAlignment(
			Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignRight)
		# Create GUI elements
		self.__main_page_selector = QComboBox()
		self.__input_label = QLabel("Input:")
		self.__output_label = QLabel("Output:")
		self.__input_text = QPlainTextEdit()
		self.__output_text = QPlainTextEdit()
		self.__start_button = QPushButton("Start")
		self.__cancel_button = QPushButton("Cancel")
		self.__clear_button = QPushButton("Clear")
		self.__settings_page_selector = QComboBox()
		# TODO: See if this could work (rather than using fixed size for the page banner container).
		#		This would be helpful because the page banner's height is determined by the largest widget
		#		the largest widget that exists in any of its widgets (meaning that smaller widgets
		#		have extra whitespace around them).
		#		NB: IT MIGHT BE EASIEST TO FIX THIS BY USING CONSTANT HEIGHT FOR EVERYTHING IN THE PAGE BANNER
		# self.__settings_page_selector.setSizeAdjustPolicy(
		# 	QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon
		# )
		self.__settings_input_label_1 = QLabel("Setting 1:")
		self.__settings_input_label_2 = QLabel("Setting 2:")
		self.__settings_input_label_3 = QLabel("Setting 3:")
		self.__settings_input_label_4 = QLabel("Setting 4:")
		self.__settings_input_label_5 = QLabel("Setting 5:")
		self.__settings_input_label_6 = QLabel("Setting 6:")
		self.__settings_input_label_7 = QLabel("Setting 7:")
		self.__settings_input_label_8 = QLabel("Setting 8:")
		self.__settings_input_1 = QComboBox()
		self.__settings_input_2 = QComboBox()
		self.__settings_input_3 = QComboBox()
		self.__settings_input_4 = QComboBox()
		self.__settings_input_5 = QComboBox()
		self.__settings_input_6 = QComboBox()
		self.__settings_input_7 = QComboBox()
		self.__settings_input_8 = QComboBox()
		# Configure GUI elements
		self.__main_page_selector.addItems([
			MAIN_PAGE.HOME.value,
			MAIN_PAGE.SETTINGS.value
		])
		self.__main_page_selector.setFixedWidth(MAIN_PAGE_SELECTOR_WIDTH)
		self.__output_text.setReadOnly(True)
		self.__settings_page_selector.addItems([
			SETTINGS_PAGE.GENERAL.value,
			SETTINGS_PAGE.ADVANCED.value
		])
		self.__settings_page_selector.setFixedWidth(SETTINGS_PAGE_SELECTOR_WIDTH)
		self.__settings_input_1.setFixedWidth(SETTINGS_INPUT_WIDTH)
		self.__settings_input_2.setFixedWidth(SETTINGS_INPUT_WIDTH)
		self.__settings_input_3.setFixedWidth(SETTINGS_INPUT_WIDTH)
		self.__settings_input_4.setFixedWidth(SETTINGS_INPUT_WIDTH)
		self.__settings_input_5.setFixedWidth(SETTINGS_INPUT_WIDTH)
		self.__settings_input_6.setFixedWidth(SETTINGS_INPUT_WIDTH)
		self.__settings_input_7.setFixedWidth(SETTINGS_INPUT_WIDTH)
		self.__settings_input_8.setFixedWidth(SETTINGS_INPUT_WIDTH)
		self.__settings_input_1.addItems([
			"Value 1A",
			"Value 1B",
			"Value 1C"
		])
		self.__settings_input_2.addItems([
			"Value 2A",
			"Value 2B",
			"Value 2C"
		])
		self.__settings_input_3.addItems([
			"Value 3A",
			"Value 3B",
			"Value 3C"
		])
		self.__settings_input_4.addItems([
			"Value 4A",
			"Value 4B",
			"Value 4C"
		])
		self.__settings_input_5.addItems([
			"Value 5A",
			"Value 5B",
			"Value 5C"
		])
		self.__settings_input_6.addItems([
			"Value 6A",
			"Value 6B",
			"Value 6C"
		])
		self.__settings_input_7.addItems([
			"Value 7A",
			"Value 7B",
			"Value 7C"
		])
		self.__settings_input_8.addItems([
			"Value 8A",
			"Value 8B",
			"Value 8C"
		])
		# Connect GUI element signals
		self.__main_page_selector.currentTextChanged.connect(self.selectMainPage)
		self.__settings_page_selector.currentTextChanged.connect(self.selectSettingsPage)
		self.__start_button.clicked.connect(self.startProcessing)
		self.__cancel_button.clicked.connect(self.cancelProcessing)
		self.__clear_button.clicked.connect(self.clearAllText)
		self.__input_text.textChanged.connect(self.refreshDisplay)
		# Add elements to layouts
		self.__main_layout.addWidget(self.__main_banner, 									0, 0, 1, 1)
		self.__main_layout.addWidget(self.__main_page_container,							1, 0, 1, 1)
		##### Place other main banner items here
		self.__main_banner_layout.addWidget(self.__page_banner_container)
		self.__main_banner_layout.addStretch() # Add space to shift subsequent items across
		self.__main_banner_layout.addWidget(self.__main_page_selector)
		self.__settings_banner_layout.addWidget(self.__settings_page_selector)
		self.__settings_page_layout.addWidget(self.__settings_page_container,				0, 0, 1, 1)
		self.__home_page_layout.addWidget(self.__input_label,								0, 0, 1, 1)
		self.__home_page_layout.addWidget(self.__input_text, 								1, 0, 1, 1)
		self.__home_page_layout.addWidget(self.__output_label,								3, 0, 1, 1)
		self.__home_page_layout.addWidget(self.__output_text,								4, 0, 1, 1)
		self.__home_button_layout.addWidget(self.__start_button, 							0, 0, 1, 1)
		self.__home_button_layout.addWidget(self.__cancel_button,							0, 1, 1, 1)
		self.__home_button_layout.addWidget(self.__clear_button, 							0, 2, 1, 1)
		self.__settings_page1_layout.addWidget(self.__settings_page1_header_separator,		0, 0, 1, 3)
		self.__settings_page1_layout.addWidget(self.__settings_page1_left_column,			1, 0, 1, 1)
		self.__settings_page1_layout.addWidget(self.__settings_page1_column_separator,		1, 1, 1, 1)
		self.__settings_page1_layout.addWidget(self.__settings_page1_right_column,			1, 2, 1, 1)
		self.__settings_page2_layout.addWidget(self.__settings_page2_header_separator,		0, 0, 1, 3)
		self.__settings_page2_layout.addWidget(self.__settings_page2_left_column,			1, 0, 1, 1)
		self.__settings_page2_layout.addWidget(self.__settings_page2_column_separator,		1, 1, 1, 1)
		self.__settings_page2_layout.addWidget(self.__settings_page2_right_column,			1, 2, 1, 1)
		self.__settings_page1_left_layout.addWidget(self.__settings_input_label_1,			0, 0, 1, 1)
		self.__settings_page1_left_layout.addWidget(self.__settings_input_label_2,			1, 0, 1, 1)
		self.__settings_page1_left_layout.addWidget(self.__settings_input_1,				0, 1, 1, 1)
		self.__settings_page1_left_layout.addWidget(self.__settings_input_2,				1, 1, 1, 1)
		self.__settings_page1_right_layout.addWidget(self.__settings_input_label_3,			0, 0, 1, 1)
		self.__settings_page1_right_layout.addWidget(self.__settings_input_label_4,			1, 0, 1, 1)
		self.__settings_page1_right_layout.addWidget(self.__settings_input_3,				0, 1, 1, 1)
		self.__settings_page1_right_layout.addWidget(self.__settings_input_4,				1, 1, 1, 1)
		self.__settings_page2_left_layout.addWidget(self.__settings_input_label_5,			0, 0, 1, 1)
		self.__settings_page2_left_layout.addWidget(self.__settings_input_label_6,			1, 0, 1, 1)
		self.__settings_page2_left_layout.addWidget(self.__settings_input_5,				0, 1, 1, 1)
		self.__settings_page2_left_layout.addWidget(self.__settings_input_6,				1, 1, 1, 1)
		self.__settings_page2_right_layout.addWidget(self.__settings_input_label_7,			0, 0, 1, 1)
		self.__settings_page2_right_layout.addWidget(self.__settings_input_label_8,			1, 0, 1, 1)
		self.__settings_page2_right_layout.addWidget(self.__settings_input_7,				0, 1, 1, 1)
		self.__settings_page2_right_layout.addWidget(self.__settings_input_8,				1, 1, 1, 1)
		# Add child layouts to parent layouts
		self.__home_page_layout.addLayout(self.__home_button_layout,						2, 0, 1, 1)
		# Add pages to containers
		self.__main_page_container.addWidget(self.__home_page)
		self.__main_page_container.addWidget(self.__settings_page)
		self.__page_banner_container.addWidget(self.__home_banner)
		self.__page_banner_container.addWidget(self.__settings_banner)
		self.__settings_page_container.addWidget(self.__settings_page1)
		self.__settings_page_container.addWidget(self.__settings_page2)
		# Add containers to window
		self.setCentralWidget(self.__main_container)
		# Initialise window state
		self.__current_main_page = MAIN_PAGE.HOME
		self.__main_page_container.setCurrentWidget(self.__home_page)
		self.__page_banner_container.setCurrentWidget(self.__home_banner)
		self.__current_settings_page = SETTINGS_PAGE.GENERAL
		self.__settings_page_container.setCurrentWidget(self.__settings_page1)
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

	def selectMainPage(self, pageName):
		try:
			self.__current_main_page = MAIN_PAGE(pageName)
			if self.__current_main_page == MAIN_PAGE.HOME:
				self.__main_page_container.setCurrentWidget(self.__home_page)
				self.__page_banner_container.setCurrentWidget(self.__home_banner)
			elif self.__current_main_page == MAIN_PAGE.SETTINGS:
				self.selectSettingsPage(SETTINGS_PAGE.GENERAL.value)
				self.__settings_page_selector.setCurrentText(SETTINGS_PAGE.GENERAL.value)
				self.__main_page_container.setCurrentWidget(self.__settings_page)
				self.__page_banner_container.setCurrentWidget(self.__settings_banner)
			else:
				ERROR(f"Unsupported main page selected: {pageName}")
		except ValueError:
			ERROR(f"Invalid main page name provided for page selection: {pageName}")

	def selectSettingsPage(self, pageName):
		try:
			self.__current_settings_page = SETTINGS_PAGE(pageName)
			if self.__current_settings_page == SETTINGS_PAGE.GENERAL:
				self.__settings_page_container.setCurrentWidget(self.__settings_page1)
			elif self.__current_settings_page == SETTINGS_PAGE.ADVANCED:
				self.__settings_page_container.setCurrentWidget(self.__settings_page2)
			else:
				ERROR(f"Unsupported settings page selected: {pageName}")
		except ValueError:
			ERROR(f"Invalid settings page name provided for page selection: {pageName}")

	def setState(self, newState):
		self.__current_state = newState
		self.refreshDisplay()

	def refreshDisplay(self):
		if self.__current_state == WINDOW_STATE.RUNNING:
			self.__main_page_selector.setEnabled(False)
			self.__input_text.setReadOnly(True)
			self.__start_button.setEnabled(False)
			self.__cancel_button.setEnabled(True)
			self.__clear_button.setEnabled(False)
		elif self.__current_state == WINDOW_STATE.RESTING:
			input_text_is_not_empty = self.__input_text.toPlainText() != EMPTY_STRING
			output_text_is_not_empty = self.__output_text.toPlainText() != EMPTY_STRING
			self.__main_page_selector.setEnabled(True)
			self.__input_text.setReadOnly(False)
			self.__start_button.setEnabled(input_text_is_not_empty)
			self.__cancel_button.setEnabled(False)
			self.__clear_button.setEnabled(input_text_is_not_empty or output_text_is_not_empty)
		else:
			WARNING(f"Unsupported window state detected (during refresh): {self.__current_state}")