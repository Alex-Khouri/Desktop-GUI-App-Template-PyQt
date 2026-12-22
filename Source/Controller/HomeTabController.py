from Config import *
from Globals import *

from Model.HomeTab import *

class HomeTabController:
	def __init__(self, createFirstTab):
		self.__tabs: dict[str, HomeTab] = dict()
		self.__ordered_tabs: list[HomeTab] = list()
		if createFirstTab: self.addTab()

	def getTabs(self):
		return self.__ordered_tabs

	def getTab(self, tabName:str):
		return self.__tabs.get(tabName, None)

	def getTab(self, tabIndex:int):
		if (tabIndex < 0 or tabIndex >= len(self.__ordered_tabs)):
			ERROR(SOURCE.HOME_TAB_CONTROLLER,
			    f"Unable to retrieve tab using invalid index: {tabIndex}")
			return None
		return self.__ordered_tabs[tabIndex]

	def getTabCount(self):
		return len(self.__tabs)

	def addTab(self):
		newTabName = f"[ {len(self.__ordered_tabs) + 1} ]"
		if newTabName in self.__tabs:
			ERROR(SOURCE.HOME_TAB_CONTROLLER,
			    f"Unable to add '{newTabName}' tab, as it already exists in collection")
			return
		newTab = HomeTab(newTabName)
		self.__tabs[newTabName] = newTab
		self.__ordered_tabs.append(newTab)


	def removeTab(self, tabName:str):
		removedTab = self.__tabs.pop(tabName, None)
		if removedTab == None:
			ERROR(SOURCE.HOME_TAB_CONTROLLER,
				f"Unable to remove '{tabName}' tab, as it doesn't exist in collection")
			return
		try:
			self.__ordered_tabs.remove(removedTab)
		except Exception as e:
			ERROR(SOURCE.HOME_TAB_CONTROLLER,
				f"Unable to remove '{tabName}' tab, due to runtime exception:\n{e}")

	def setTabName(self, currentName:str, newName:str):
		targetTab = self.__tabs.get(currentName, None)
		if targetTab == None:
			ERROR(SOURCE.HOME_TAB_CONTROLLER,
				f"Unable to rename {currentName} tab, as no tab with that name exists")
			return
		targetTab.setName(newName, SOURCE.HOME_TAB_CONTROLLER)