import time
from motor import MotorController

motors = MotorController()

print("Motor test starting...")

while True:
    print("Forward")
    motors.forward(512)
    time.sleep(1)

    print("Backward")
    motors.backward(512)
    time.sleep(1)

    print("Left")
    motors.left(512)
    time.sleep(1)

    print("Right")
    motors.right(512)
    time.sleep(1)

    print("Stop")
    motors.stop()
    time.sleep(1)