from PyQt6.QtCore import QRunnable, QThreadPool, QObject, pyqtSignal, pyqtSlot
from PyQt6.QtWidgets import QApplication, QWidget, QLabel
import sys

from Globals import *
from Window import Window
from Worker import Worker

# application = QApplication(sys.argv)

class Application(QApplication):
	def __init__(self):
		super().__init__(sys.argv)
		# Input Data
		self.inputText = EMPTY_STRING

		# Output Data
		self.outputText = EMPTY_STRING

		# Output Data
		# TODO: Add these

		# Qt Components
		self.window = Window()
		self.threadpool = QThreadPool()
		# TODO: Ensure that `self.inputText` is being passed by reference (rather than value)
		self.processTextWorker = Worker(self.processText, self.inputText)

		# Thread Allocation
		self.threadpool.start(self.processTextWorker)

		# Signal Connection
		self.processTextWorker.signals.result.connect(self.updateOutputDisplay)

		# State Properties
		self.analysisRunning = False

	def processText(self, text):
		# TODO: Complete this
		pass

	def updateOutputDisplay(self, newText):
		# TODO: Complete this
		self.outputText = newText

	def triggerTextProcessing(self):
		self.inputText = ""	# TODO: Retrieve text from input widget element
		self.processTextWorker.run()
		# TODO: Retrieve output from worker, then display on ouput widget element

	def run(self):
		print("Starting app...")
		self.window.show()
		sys.exit(super().exec())
		print("Stopping app...")

app = Application()
app.run()