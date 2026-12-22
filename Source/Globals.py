from datetime import datetime
from enum import Enum

class SOURCE(Enum):
	NULL					= "NULL"
	APP						= "App"
	BACKGROUND_WORKER		= "BackgroundWorker"
	GLOBALS					= "Globals"
	HOME_TAB				= "HomeTab"
	HOME_TAB_CONTROLLER		= "HomeTabController"
	MAIN_WINDOW				= "MainWindow"

class MAIN_PAGE(Enum):
	NULL		= "NULL"
	HOME		= "Home"
	SETTINGS	= "Settings"

class SETTINGS_PAGE(Enum):
	NULL			= "NULL"
	GENERAL			= "General"
	ADVANCED		= "Advanced"

class WINDOW_STATE(Enum):
	NULL 		= "NULL"
	RUNNING 	= "RUNNING"
	RESTING 	= "STOPPED"

def DEBUG(source:SOURCE, text):
	print(f"DEBUG [{datetime.now()}] [{source.value}]: {text}")

def LOG(source:SOURCE, text):
	print(f"LOG [{datetime.now()}] [{source.value}]: {text}")

def ASSERT(condition, source:SOURCE, text):
	if not condition:
		print(f"ASSERTION FAILURE [{datetime.now()}] [{source.value}]: {text}")

def ERROR(source:SOURCE, text):
	print(f"ERROR [{datetime.now()}] [{source.value}]: {text}")

def WARNING(source:SOURCE, text):
	print(f"WARNING [{datetime.now()}] [{source.value}]: {text}")