# Library imports
from vex import *

# Brain should be defined by default
brain=Brain()

controller = Controller()

brain.screen.print("Hello V5")


while True:
    if controller.buttonR1.pressing():

