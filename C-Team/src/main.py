#---------------------------------------------------#
# C-Team code                                       #
# Assigned programmers: Henry, Sydney               #
#---------------------------------------------------#

#####################################################
#    TO DO                                          #
#    -   finish arm thingy                          #
#    -   bugfix random sentence easter egg function #
#    -   wait for robot to be completely built      #
#    -   idk                                        #
#####################################################

from vex import *
import random

# hey its init
cerebrum = Brain()
# init controller thingy
ctrlr = Controller(PRIMARY)
randomLines = ["hello world", "shimmy shimmy ay shimmy ay shimmy yaa", "pizza", "pizza ea skibidi toilet", "doggy gd", "i <3 limbus company", "bippity boppity booo", "fart", "h", "clanker", "lowk sub to @oofybruh9", "glizzbomb"]
global randomRunning
randomRunning = 0
def randomings():
    global randomRunning
    if randomRunning == 1:
        return
    else:
        randomRunning = 1
    time.sleep(5)
    randomChoice = random.choice(randomLines)
    cerebrum.screen.print(randomChoice)
    cerebrum.screen.next_row()
    ctrlr.screen.print(randomChoice)
    ctrlr.screen.next_row()
    randomRunning = 0
    
# init all motors
'''
motorArm: REVERSE IS UP, FORWARD IS DOWN
'''
# arm motor defs
motorArm2 = Motor(Ports.PORT16) ###!!!! CURRENTLY UNDEFINED FOR NOW !!!!
motorArm1 = Motor(Ports.PORT21) ###!!!! CURRENTLY UNDEFINED FOR NOW !!!!
motorClaw = Motor(Ports.PORT2)
# drivetrain motor defs
motorWTL  = Motor(Ports.PORT20)
motorWTR  = Motor(Ports.PORT1, GearSetting.RATIO_18_1, True)
motorWBL  = Motor(Ports.PORT11)
motorWBR  = Motor(Ports.PORT10, GearSetting.RATIO_18_1, True)
# motor groups for "drivetrain"
motorWGL  = MotorGroup(motorWTL, motorWBL)
motorWGR  = MotorGroup(motorWTR, motorWBR)
# motorArm.spin_for(REVERSE, 90, DEGREES)
# controller move it move it
def autonomousThingy():
    # write autonomous code here...
    cerebrum.screen.print("autonomous mode enabled")
global armUp
global clawOpen
clawOpen = 0
armUp = 0
while True:
    randomings()
    # controller to drivetrain
    forward = ctrlr.axis3.position() # Left stick up/down
    turn = ctrlr.axis1.position()    # Left stick left/right
    # small deadband for stick drift (if any)
    if abs(forward) < 5:
        forward = 0
    if abs(turn) < 5:
        turn = 0
    # mathing
    left_speed = forward + turn
    right_speed = forward - turn
    # Spinning
    motorWGL.spin(FORWARD, left_speed, RPM)
    motorWGR.spin(FORWARD, right_speed, RPM)
    # controller to arm and claw
    # ctrlr to arm functions
    # !!!!!!!!!!!!!!!!! ARM IS BROKEN !!!!!!!!!!!!!!!!!!!!!
    # !!!!!!!!!!!!!!!!  TO BE 
    if ctrlr.buttonL1.pressing():
        if clawOpen == 0:
            clawOpen = 1
            motorClaw.spin_to_position(90, DEGREES, 100, RPM, False)
        elif clawOpen == 1:
            clawOpen = 0
            motorClaw.spin_to_position(-90, DEGREES, 100, RPM, False)
        elif not motorClaw.is_done():
            pass
    if ctrlr.buttonR1.pressing():
        if armUp == 0:
            armUp = 1
            motorArm1.spin_to_position(90, DEGREES, 100, RPM, True)
            motorArm2.spin_to_position(90, DEGREES, 100, RPM, True)
        elif armUp == 1:
            armUp = 0
            motorArm1.spin_to_position(-90, DEGREES, 100, RPM, True)
            motorArm2.spin_to_position(-90, DEGREES, 100, RPM, True)
        elif not motorArm1.is_done() and not motorArm2.is_done():
            pass

