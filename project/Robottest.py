#!/usr/bin/env python3

"""
This test is used to collect data from the ultrasonic sensor.
It must be run on the robot.
"""

from utils import sound
from utils.brick import TouchSensor, EV3UltrasonicSensor, wait_ready_sensors, reset_brick, Motor
from time import sleep


DELAY_SEC = 0.3  # seconds of delay between measurements
SOUND1 = sound.Sound(duration=0.3, pitch="A4", volume=100)
SOUND2 = sound.Sound(duration=0.3, pitch="A3", volume=100)
SOUND3 = sound.Sound(duration=0.3, pitch="A2", volume=100)
SOUND4 = sound.Sound(duration=0.3, pitch="A1", volume=100)


#4 sounds of the robot
def play_sound1():
    "Play a single note."
    SOUND1.play()
    SOUND1.wait_done()

def play_sound2():
    "Play a single note."
    SOUND2.play()
    SOUND2.wait_done()

def play_sound3():
    "Play a single note."
    SOUND3.play()
    SOUND3.wait_done()

def play_sound4():
    "Play a single note."
    SOUND4.play()
    SOUND4.wait_done()



print("Program start.\nWaiting for sensors to turn on...")
#defining hardware setup for the robot
TOUCH_SENSOR = TouchSensor(1)
US_SENSOR = EV3UltrasonicSensor(2)
TOUCH_SENSOR2 = TouchSensor(3)
MOTOR_1 = Motor("A")
wait_ready_sensors(True) # Input True to see what the robot is trying to initialize! False to be silent.
print("Done waiting.")


def collect_continuous_us_data():
    "Collect continuous data from the ultrasonic sensor between two button presses."
    try:
        while not TOUCH_SENSOR.is_pressed():
            pass  # do nothing while waiting for first button press
        print("Touch sensor pressed")
        sleep(1)
        print("Starting to collect US distance samples")
        while not TOUCH_SENSOR.is_pressed():
            MOTOR_1.set_power(100)
            if TOUCH_SENSOR2.is_pressed():
                us_data = US_SENSOR.get_value()
                while not TOUCH_SENSOR2.is_pressed():
                    # Float value in centimeters 0, capped to 255 cm
                    if us_data < 20: # If None is given, then data collection failed that time
                        print(us_data)
                        play_sound1()
                    elif us_data<40:
                        print(us_data)
                        play_sound2()
                    elif us_data<60:
                        print(us_data)
                        play_sound3()
                    else:
                        play_sound4()
                        print(us_data)
            else:
                us_data = US_SENSOR.get_value()
                if us_data < 10: # If None is given, then data collection failed that time
                    print(us_data)
                    play_sound1()
                elif us_data<20:
                    print(us_data)
                    play_sound2()
                elif us_data<30:
                    print(us_data)
                    play_sound3()
                elif us_data<40:
                    play_sound4()
                    print(us_data)
                sleep(DELAY_SEC)
    except BaseException:  # capture all exceptions including KeyboardInterrupt (Ctrl-C)
        pass
    finally:
        print("Done collecting US distance samples")
        reset_brick() # Turn off everything on the brick's hardware, and reset it
        MOTOR_1.set_power(0) #stop the motor
        exit()

if __name__ == "__main__":
    collect_continuous_us_data()
