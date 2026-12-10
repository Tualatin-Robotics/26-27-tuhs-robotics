#----------------------------------------------------
# A-Team code
# Assigned programmers: Benjamin
# Other authors: James
#----------------------------------------------------

# Library imports
from vex import *

# Brain should be defined by default
brain=Brain()

controller = Controller()

brain.screen.print("Hello V5")





def claw_function():
    isClosed = False
    motorPos = 0
    crane_claw.set_position(0, DEGREES) # Sets internal encoder position

    while True:
    
        if controller_1.buttonB.pressing():
            crane_claw.spin_to_position(30, DEGREES)
            brain.screen.print("open")
            isClosed = False
        elif controller_1.buttonY.pressing():
            crane_claw.spin_to_position(0, DEGREES)
            brain.screen.print("closed")
            isClosed = False



def crane_lift_function():

    #while True:
        if controller_1.buttonR2.pressing():
            crane_lift.spin_for(FORWARD, 1, DEGREES,wait=False)
        else:
            if crane_lift.is_spinning():
                crane_lift.stop()


claw_function()