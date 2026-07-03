# Import necessary modules
from machine import PWM, Pin, I2C
import machine
import time
from time import sleep


def run_meter_down():
    pwm = m1_volt_meter.duty_u16()
    print(f"pwm={pwm}")
    while pwm > 1000:
        pwm -= 1000
        print(f"running down: {pwm}")
        m1_volt_meter.duty_u16(pwm)
        sleep(0.05)
    
    m1_volt_meter.duty_u16(int(0))



frequency = 500
duty=0

m1_volt_pin = machine.Pin(1)
m1_volt_meter = PWM(m1_volt_pin)
m1_volt_meter.freq(frequency)
print(duty)

dir=0
inc = 5000

try:
    while 1==1:
        print(duty)
        m1_volt_meter.duty_u16(int(duty))
        print("*******************")

        time.sleep(0.05)
        print(duty)
        if(dir==0):
            duty += inc
        if(dir==-1):
            duty -= inc
        
        if duty > 60000:
            dir=-1
        if duty < 1000:
            dir=0

except KeyboardInterrupt:
    print("Ctrl-C Pressed")
    run_meter_down()
finally:
    print("Setting to neutral")
    m1_volt_meter.duty_u16(0)
    time.sleep(1)
    m1_volt_meter.duty_u16(0)
