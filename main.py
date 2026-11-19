import ir_rx

import machine
from machine import Pin
from ir_rx.nec import NEC_8                
from ir_rx.print_error import print_error   

USE_IR_RECEIVER = True

# Callback function to execute when an IR code is received
if USE_IR_RECEIVER:
    print("IR receiver is enabled.")
else:
    print("RF receiver is enabled.")

def ir_callback(data, addr, _):
    print(f"Received NEC command! Data: 0x{data:02X}, Addr: 0x{addr:02X}")
    allLeds_off()
    if data == 0x01:
        LedRed.on()
    elif data == 0x02:
        LedBlue.on()
    elif data == 0x03:
        LedGreen.on()
    elif data == 0x04:
        LedYellow.on()
    else:
        print("Unknown command received.")
        #add buzzer thing here
        allLeds_off()

def buttonA_callback(pin):
    #configure for what we want buttons
    pass

def buttonB_callback(pin):
    #configure what we want buttons
    pass

def buttonC_callback(pin):
    #configure what we want buttons
    pass

def buttonD_callback(pin):
    #configure what we want buttons
    pass

# Setup the IR receiver
if USE_IR_RECEIVER:
    ir_pin = Pin(17, Pin.IN, Pin.PULL_UP) 

    ir_receiver = NEC_8(ir_pin, callback=ir_callback)
    ir_receiver.error_function(print_error)

if not USE_IR_RECEIVER:
    buttonA = Pin(10, Pin.IN, Pin.PULL_DOWN)
    buttonB = Pin(11, Pin.IN, Pin.PULL_DOWN)
    buttonC = Pin(12, Pin.IN, Pin.PULL_DOWN)
    buttonD = Pin(13, Pin.IN, Pin.PULL_DOWN)

    # Setup button interrupts
    buttonA.irq(trigger=Pin.IRQ_RISING | Pin.IRQ_FALLING, handler=buttonA_callback)
    buttonB.irq(trigger=Pin.IRQ_RISING | Pin.IRQ_FALLING, handler=buttonB_callback)
    buttonC.irq(trigger=Pin.IRQ_RISING | Pin.IRQ_FALLING, handler=buttonC_callback)
    buttonD.irq(trigger=Pin.IRQ_RISING | Pin.IRQ_FALLING, handler=buttonD_callback)

LedRed = Pin(18, Pin.OUT)
LedBlue = Pin(19, Pin.OUT)
LedGreen = Pin(20, Pin.OUT)
LedYellow = Pin(21, Pin.OUT)
#add buzzer pin configuration

def allLeds_off():
    LedRed.off()
    LedBlue.off()
    LedGreen.off()
    LedYellow.off()



while True:
    pass

