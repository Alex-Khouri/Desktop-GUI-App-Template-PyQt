from Config import *
from Globals import *

from Model.HomeTab import *

class HomeTabController:
	def __init__(self):
		self.__tabs: dict[str, HomeTab] = dict()
		self.__orderedTabs: list[HomeTab] = list()

	def addTab(self, newTab:HomeTab):
		newTabName = newTab.getName()
		if newTabName in self.__tabs:
			ERROR(SOURCE.HOME_TAB_CONTROLLER,
			      f"Unable to add {newTab.getName()} tab, as it already exists")
			return
		self.__tabs[newTabName] = newTab
		self.__orderedTabs.append(newTab)

	# TODO!: Finish adding methods for this controller