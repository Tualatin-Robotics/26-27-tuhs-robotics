#----------------------------------------------------
# B-Team code
# Assigned programmers: Riley
# Tank drive
# R1 raises lift, L1 lowers
#----------------------------------------------------
from vex import *

# Variables
deadzone = 10 # Stick deadzone to prevent drift
liftSpeed = 10 # Speed of lift, in degrees per frame
liftGoTo = 0 # Position the lift goes to, in degrees of motor

brain=Brain()
controller=Controller()

brain.screen.print("Running")

# Motors
rightMotor = Motor(Ports.PORT20) # For some reason the drive train only has
leftMotor = Motor(Ports.PORT11) # two motors, so left and right
liftMotorRight = Motor(Ports.PORT10) # Motor for the lift
liftMotorLeft = Motor(Ports.PORT1) # Other motor for lift

lift = MotorGroup(liftMotorRight, liftMotorLeft) # Lift.  Currently unused becasue of some errors

def drive(): # Robot drives based on the sticks.
    if abs(controller.axis2.position()) > deadzone:
        rightMotor.spin(REVERSE, controller.axis2.position())
    else:
        rightMotor.stop()
    if abs(controller.axis3.position()) > deadzone:
        leftMotor.spin(FORWARD, controller.axis3.position())
    else:
        leftMotor.stop()

def moveLift(): # In theory R1 raises the lift and L1 lowers it, but it's too heavy right now.
    if controller.buttonR1.pressing():
        liftGoTo = liftGoTo + liftSpeed
    elif controller.buttonL1.pressing():
        liftGoTo = liftGoTo - liftSpeed

    liftMotorRight.spin_to_position(liftGoTo, DEGREES, 100, PERCENT, wait=False)
    liftMotorLeft.spin_to_position((-1 * liftGoTo), DEGREES, 100, wait=False)
    brain.screen.print(liftGoTo)

while 1:
    drive()
    moveLift()

        

        
