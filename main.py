from machine import Pin, PWM, I2C
import time
from lcd_1in14 import LCD_1inch14
from imu import MPU6050

#Screen
pwm = PWM(Pin(13))
pwm.freq(1000) #1000 Hz display
pwm.duty_u16(32768) #50% birghtness

lcd = LCD_1inch14()

#Sensor
i2c = I2C(0, sda=Pin(20), scl=Pin(21), freq=400000)
mpu = MPU6050(i2c)

#Buttons
toggleButton = Pin(15, Pin.IN, Pin.PULL_UP)  # lcd_1in14.py line 180+
allButton = Pin(17, Pin.IN, Pin.PULL_UP)

show_accel = True

current_toggle = toggleButton.value()
last_toggle = 1

while True:


    current_toggle = toggleButton.value()
    if last_toggle == 1 and current_toggle == 0:
        show_accel = not show_accel

    last_toggle = current_toggle


    show_all = (allButton.value() == 0)

    ax, ay, az = mpu.accel.x, mpu.accel.y, mpu.accel.z
    gx, gy, gz = mpu.gyro.x, mpu.gyro.y, mpu.gyro.z

    lcd.fill(lcd.white)

    if show_all:
        lcd.text("Combination", 10, 30, lcd.red)
        lcd.text("AX:{:+.2f} AY:{:+.2f} AZ:{:+.2f}".format(ax, ay, az), 10, 60, lcd.green)
        lcd.text("GX:{:+.2f} GY:{:+.2f} GZ:{:+.2f}".format(gx, gy, gz), 10, 85, lcd.green)

    else:
        if show_accel:
            lcd.text("Acceleration (g)", 10, 30, lcd.red)
            lcd.text("AX:{:+.2f} AY:{:+.2f} AZ:{:+.2f}".format(ax, ay, az), 10, 60, lcd.green)
        else:
            lcd.text("Gyroscope (deg/s)", 10, 30, lcd.red)
            lcd.text("GX:{:+.2f} GY:{:+.2f} GZ:{:+.2f}".format(gx, gy, gz), 10, 85, lcd.green)

    lcd.show()
    time.sleep(0.1)


