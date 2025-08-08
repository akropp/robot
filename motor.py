from machine import Pin, PWM

class MotorController:
    def __init__(self):
        # Motor 1 (left)
        self.M1_DIR = Pin(17, Pin.OUT)   # M1
        self.M1_PWM = PWM(Pin(16), freq=1000)  # E1

        # Motor 2 (right)
        self.M2_DIR = Pin(14, Pin.OUT)   # M2
        self.M2_PWM = PWM(Pin(27), freq=1000)  # E2

    def forward(self, speed=512):
        self.M1_DIR.value(0)
        self.M2_DIR.value(1)
        self.M1_PWM.duty(speed)
        self.M2_PWM.duty(speed)

    def backward(self, speed=512):
        self.M1_DIR.value(1)
        self.M2_DIR.value(0)
        self.M1_PWM.duty(speed)
        self.M2_PWM.duty(speed)

    def left(self, speed=512):
        self.M1_DIR.value(1)
        self.M2_DIR.value(1)
        self.M1_PWM.duty(speed)
        self.M2_PWM.duty(speed)

    def right(self, speed=512):
        self.M1_DIR.value(0)
        self.M2_DIR.value(0)
        self.M1_PWM.duty(speed)
        self.M2_PWM.duty(speed)

    def stop(self):
        self.M1_PWM.duty(0)
        self.M2_PWM.duty(0)