import ir_rx

import machine, time, math
from machine import Pin, PWM
from ir_rx.nec import NEC_8                
from ir_rx.print_error import print_error   

USE_IR_RECEIVER = True

ticks = 0

# Callback function to execute when an IR code is received
if USE_IR_RECEIVER:
    print("IR receiver is enabled.")
else:
    print("RF receiver is enabled.")

def ir_callback(data, addr, _):
    print(f"Received NEC command! Data: 0x{data:02X}, Addr: 0x{addr:02X}")
    if data == 0x01:
        motors_turn_right()
        userLed.low()
        print("command 1 received")
        pass
    elif data == 0x02:
        motors_reverse()
        userLed.low()
        print("command 2 received")
        pass
    elif data == 0x03:
        motors_forward()
        userLed.low()
        print("command 3 received")
        pass
    elif data == 0x04:
        motors_turn_left()
        userLed.low()
        print("command 4 received")
        pass
    elif data == 0x05:
        motors_stop()
        print("emergency stop command received")
        userLed.low()
        pass
    else:
        print("Unknown command received.")
        userLed.high()
        

def buttonA_callback(pin):
    #configure for what we want buttons
    print("Button A pressed")
    motors_forward()
    pass

def buttonB_callback(pin):
    #configure what we want buttons
    print("Button B pressed")
    motors_stop()
    pass

def buttonC_callback(pin):
    #configure what we want buttons
    print("Button C pressed")
    motors_reverse()
    pass

def buttonD_callback(pin):
    #configure what we want buttons
    print("Button D pressed")
    motors_turn_left()
    pass

# Setup the IR receiver
if USE_IR_RECEIVER:
    ir_pin = Pin(18, Pin.IN)  

    ir_receiver = NEC_8(ir_pin, callback=ir_callback)
    ir_receiver.error_function(print_error)

if not USE_IR_RECEIVER:
    buttonA = Pin(4, Pin.IN, Pin.PULL_DOWN)
    buttonB = Pin(5, Pin.IN, Pin.PULL_DOWN)
    buttonC = Pin(6, Pin.IN, Pin.PULL_DOWN)
    buttonD = Pin(7, Pin.IN, Pin.PULL_DOWN)

    # Setup button interrupts
    buttonA.irq(trigger=Pin.IRQ_RISING | Pin.IRQ_FALLING, handler=buttonA_callback)
    buttonB.irq(trigger=Pin.IRQ_RISING | Pin.IRQ_FALLING, handler=buttonB_callback)
    buttonC.irq(trigger=Pin.IRQ_RISING | Pin.IRQ_FALLING, handler=buttonC_callback)
    buttonD.irq(trigger=Pin.IRQ_RISING | Pin.IRQ_FALLING, handler=buttonD_callback)


pwm_rate = 2000
ain1_ph = Pin(12, Pin.OUT)  
ain2_en = PWM(Pin(13), freq = pwm_rate)    

ain1_ph_2 = Pin(14, Pin.OUT)
ain2_en_2 = PWM(Pin(15), freq = pwm_rate)

ain2_en.duty_u16(0)         # start OFF

ain2_en_2.duty_u16(0)       # start OFF

pwm = min(max(int(2**16 * abs(.25)), 0), 65535)

def motors_forward():
    print("Motor Foward") 
    # Motor 1
    ain1_ph.high()
    ain2_en.duty_u16(pwm)  

    # motor 2
    ain1_ph_2.low()
    ain2_en_2.duty_u16(pwm) 

def motors_stop():
    print("Motor OFF")
    
    #Motor 1
    ain1_ph.low()
    ain2_en.duty_u16(0)
    
    #motor 2
    ain1_ph_2.low()
    ain2_en_2.duty_u16(0)

def motors_turn_left():
    print("Motor turn left")

    ain1_ph.high()
    ain2_en.duty_u16(pwm)

    ain1_ph_2.high()
    ain2_en_2.duty_u16(pwm)

def motors_turn_right():
    print("motor turn right")

    ain1_ph.low()
    ain2_en.duty_u16(pwm)

    ain1_ph_2.low()
    ain2_en_2.duty_u16(pwm)

def motors_reverse():
    print("motor reverse")
    ain1_ph.low()
    ain2_en.duty_u16(pwm)  

    ain1_ph_2.high()
    ain2_en_2.duty_u16(pwm) 


userLed = Pin(3, Pin.OUT)

while True:
    if USE_IR_RECEIVER:
        pass


