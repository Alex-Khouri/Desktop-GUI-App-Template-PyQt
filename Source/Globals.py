from datetime import datetime
from enum import Enum

# GUI
WINDOW_WIDTH				= 800
WINDOW_HEIGHT				= 600
WINDOW_TITLE 				= "App"

# MISCELLANEOUS
EMPTY_STRING = ""

# TODO: Add 'Source' enum

def DEBUG(text):
	print(f"DEBUG [{datetime.now()}]: {text}")

def LOG(text):
	print(f"LOG [{datetime.now()}]: {text}")

def ERROR(text):
	print(f"ERROR [{datetime.now()}]: {text}")

def ERROR_IF(condition, text):
	if condition:
		print(f"ERROR [{datetime.now()}]: {text}")

def WARNING(text):
	print(f"WARNING [{datetime.now()}]: {text}")

def WARNING_IF(condition, text):
	if condition:
		print(f"WARNING [{datetime.now()}]: {text}")