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

DRIVE_SPEED = 5

CRANE_SPEED = 60

# Wheels
front_left = Motor(Ports.PORT10, GearSetting.RATIO_18_1, False)
front_right = Motor(Ports.PORT1, GearSetting.RATIO_18_1, False)
back_left = Motor(Ports.PORT20, GearSetting.RATIO_18_1, False)
back_right = Motor(Ports.PORT11, GearSetting.RATIO_18_1, False)

# Crane
crane_lift_motor_a = Motor(Ports.PORT2, GearSetting.RATIO_18_1, True)
crane_lift_motor_b = Motor(Ports.PORT3, GearSetting.RATIO_18_1, False)
crane_lift = MotorGroup(crane_lift_motor_a, crane_lift_motor_b)
crane_claw = Motor(Ports.PORT4, GearSetting.RATIO_18_1, False)

claw_closed_angle = 0 # This does not need to be 0
claw_open_angle = 40
current_claw_angle = 0

isClosed = False
motorPos = 0
crane_claw.set_position(0, DEGREES) # Sets internal encoder position

current_crane_position = 0
crane_lift.set_position(0, DEGREES) # Sets internal encoder position

def claw_function():
    # this should toggle open and closed by pressing the B button
    current_claw_angle = 0 # This line prevents a weird error, will eventually remove once source of error is identified

    if controller.buttonB.pressing():
        current_claw_angle = claw_open_angle
        brain.screen.print("open")
        isClosed = False
    elif controller.buttonY.pressing():
        current_claw_angle = claw_closed_angle
        brain.screen.print("closed")
        isClosed = False

    crane_claw.spin_to_position(current_claw_angle, DEGREES)



def crane_lift_function():
    """if controller.buttonR2.pressing():
        print("Pressing R2")
        crane_lift.spin_for(FORWARD, 1, DEGREES,wait=False)
    else:
        if crane_lift.is_spinning():
            crane_lift.stop()"""
    
    if(controller.buttonR2.pressing()):
        current_crane_position += CRANE_SPEED
    
    crane_lift.spin_to_position(current_crane_position, DEGREES)


while True:
    # Drive
    left_stick = controller.axis3.position()
    right_stick = controller.axis2.position()
    
    left_side_speed = left_stick * DRIVE_SPEED
    right_side_speed = right_stick * DRIVE_SPEED

    # Maybe reverse and swap control sticks?
    # Manual transmission with up and down buttons
    front_left.spin(REVERSE, left_side_speed, RPM)
    back_left.spin(REVERSE, left_side_speed, RPM)
    front_right.spin(FORWARD, right_side_speed, RPM)
    back_right.spin(FORWARD, right_side_speed, RPM)
    
    claw_function()
    
    # Crane - to be separated into function
    # R1 and R2 control crane
    if(controller.buttonR1.pressing()):
        crane_lift.spin(FORWARD, CRANE_SPEED, RPM)
        current_crane_position = crane_lift.position(DEGREES)
    elif(controller.buttonR2.pressing()):
        crane_lift.spin(FORWARD, -CRANE_SPEED, RPM)
        current_crane_position = crane_lift.position(DEGREES)
    else:
        crane_lift.stop()
        crane_lift.spin_to_position(current_crane_position, DEGREES, 100, RPM)
