# Library imports
from vex import *

# Brain should be defined by default
brain = Brain()

controller = Controller(PRIMARY)

def init():

def auton():
    # Write code for the Autonomous period in here
    pass

def opcontrol():
    # Write code for the Operator Control period in here
    while True:
        # Main loop
        pass

competition = Competition(auton, opcontrol)
init()