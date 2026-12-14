from Config import *
from Globals import *

class HomeTab:
	def __init__(self, name=HOME_TAB_DEFAULT_BASE_NAME):
		self.__name = EMPTY_STRING
		self.__input_text = EMPTY_STRING
		self.__output_text = EMPTY_STRING

	def getName(self):
		return self.__name

	def getInputText(self):
		return self.__input_text

	def getOutputText(self):
		return self.__output_text

	def setName(self, newName):
		self.__name = newName

	def setInputText(self, newText):
		self.__input_text = newText

	def setOutputText(self, newText):
		self.__output_text = newText