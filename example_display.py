from machine import Pin, PWM
from lcd_1in14 import LCD_1inch14
import time

pwm = PWM(Pin(13))
pwm.freq(1000)
pwm.duty_u16(32768)

lcd = LCD_1inch14()

lcd.fill(lcd.white)
lcd.text("Franz, Chris, Moritz", 40, 40, lcd.blue)
lcd.show()

while True:
    time.sleep(1)
