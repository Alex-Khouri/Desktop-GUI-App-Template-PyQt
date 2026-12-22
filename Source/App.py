import sys

from Config import *
from Globals import *
from View.MainWindow import *

class Application(QApplication):
	def __init__(self):
		super().__init__(sys.argv)
		# Input Data
		self.inputText = EMPTY_STRING
		# Output Data
		self.outputText = EMPTY_STRING
		# Qt Components
		self.main_window = MainWindow()
		self.threadpool = QThreadPool()

	def run(self):
		print("Starting app...")
		self.main_window.show()
		sys.exit(super().exec())
		print("Stopping app...")

app = Application()
app.run()