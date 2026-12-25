from PyQt6.QtCore import QRunnable, QObject, pyqtSignal, pyqtSlot
import time

from Config import *
from Globals import *

class WorkerSignals(QObject):
	finished = pyqtSignal()
	update = pyqtSignal(str)

class BackgroundWorker(QRunnable):
	def __init__(self, inputText, *args, **kwargs):
		super().__init__()
		self.args = args
		self.kwargs = kwargs
		self.signals = WorkerSignals()
		self.__running = False
		self.__inputText = inputText

	@pyqtSlot(str)
	def run(self):
		self.__running = True
		outputText = ""
		for character in self.__inputText:
			if not self.__running: break
			time.sleep(0.2)
			if not self.__running: break
			outputText += character
			self.signals.update.emit(outputText)
		self.signals.finished.emit()

	@pyqtSlot()
	def stop(self):
		self.__running = False