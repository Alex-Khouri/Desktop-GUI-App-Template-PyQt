from Config import *
from Globals import *

class HomeTab:
	def __init__(self, name:str):
		self.__name = name
		self.__input_text = EMPTY_STRING
		self.__output_text = EMPTY_STRING

	def getName(self):
		return self.__name

	def getInputText(self):
		return self.__input_text

	def getOutputText(self):
		return self.__output_text

	def setName(self, newName, source:SOURCE):
		if source != SOURCE.HOME_TAB_CONTROLLER:
			ERROR(SOURCE.HOME_TAB,
			    f"Home tab names can only be changed by the designated home tab controller (as this property is used for indexing the controller's collections)")
			return
		self.__name = newName

	def setInputText(self, newText):
		self.__input_text = newText

	def setOutputText(self, newText):
		self.__output_text = newText