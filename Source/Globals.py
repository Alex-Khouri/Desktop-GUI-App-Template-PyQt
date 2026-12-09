from datetime import datetime
from enum import Enum

class PAGE(Enum):
	NULL		= "NULL"
	HOME		= "Home"
	SETTINGS	= "Settings"

class WINDOW_STATE(Enum):
	NULL 		= "NULL"
	RUNNING 	= "RUNNING"
	RESTING 	= "STOPPED"

def DEBUG(text):
	print(f"DEBUG [{datetime.now()}]: {text}")

def LOG(text):
	print(f"LOG [{datetime.now()}]: {text}")

def ASSERT(condition, text):
	if not condition:
		print(f"ASSERTION FAILURE [{datetime.now()}]: {text}")

def ERROR(text):
	print(f"ERROR [{datetime.now()}]: {text}")

def WARNING(text):
	print(f"WARNING [{datetime.now()}]: {text}")