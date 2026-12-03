from machine import Pin, I2C
from utime import sleep
import ir_rx
import ir_tx
import machine
import time
from ir_rx.nec import NEC_8                
from ir_rx.print_error import print_error   
import seesaw


from ir_tx.nec import NEC


ir_transmitter = Pin(20, Pin.OUT)
transmitter = NEC(ir_transmitter)

# Initialize I2C. Adjust pin numbers based on your Pico's configuration
i2c = I2C(0, scl=Pin(17), sda=Pin(16), freq=100000)
print([hex(a) for a in i2c.scan()])
# Initialize the Seesaw driver with the I2C interface
# Use the Gamepad QT's I2C address from the Arduino code (0x50)
seesaw_device = seesaw.Seesaw(i2c, addr=0x50)

# Define button and joystick pin numbers as per the Arduino 
BUTTON_A = 5
BUTTON_B = 1
BUTTON_X = 6
BUTTON_Y = 2
BUTTON_START = 16
BUTTON_SELECT = 0
JOYSTICK_X_PIN = 14
JOYSTICK_Y_PIN = 15

# Button mask based on Arduino code
BUTTONS_MASK = (1 << BUTTON_X) | (1 << BUTTON_Y) | \
               (1 << BUTTON_A) | (1 << BUTTON_B) | \
               (1 << BUTTON_SELECT) | (1 << BUTTON_START)

# Define LED pins
LED_1_PIN = 1
LED_2_PIN = 3
LED_3_PIN = 6

# Initialize LED states
led_states = {
    BUTTON_A: False,
    BUTTON_B: False,
    BUTTON_X: False,
    BUTTON_Y: False,
    BUTTON_START: False,
    BUTTON_SELECT: False
}

# Initialize last button states
last_buttons = 0

# Initialize joystick center position
joystick_center_x = 511
joystick_center_y = 497

commands = [0x01,0x02,0x03,0x04, 0x05]
device_addr = 0x01


def setup_buttons():
    """Configure the pin modes for buttons."""
    seesaw_device.pin_mode_bulk(BUTTONS_MASK, seesaw_device.INPUT_PULLUP)


def read_buttons():
    """Read and return the state of each button."""
    return seesaw_device.digital_read_bulk(BUTTONS_MASK)


def set_led(pin, state):
    """Turn the LED connected to the given pin on or off."""
    pin.value(state)


def handle_button_press(button):
    """Toggle the corresponding LED state on button press."""
    global led_states
    led_states[button] = not led_states[button]

    if button == BUTTON_A:
        set_led(Pin(LED_1_PIN, Pin.OUT), led_states[button])
        transmitter.transmit(device_addr, commands[0])
        print("Transmitted command for BUTTON_A")
    elif button == BUTTON_B:
        set_led(Pin(LED_2_PIN, Pin.OUT), led_states[button])
        transmitter.transmit(device_addr, commands[1])
        print("Transmitted command for BUTTON_B")
    elif button == BUTTON_X:
        set_led(Pin(LED_3_PIN, Pin.OUT), led_states[button])
        transmitter.transmit(device_addr, commands[2])
        print("Transmitted command for BUTTON_X")
    elif button == BUTTON_Y:
        transmitter.transmit(device_addr, commands[3])
        print("Transmitted command for BUTTON_Y")
    elif button == BUTTON_START:
        print("BUTTON_START pressed")
        transmitter.transmit(device_addr, commands[4])

    print("Button", button, "is", "pressed" if led_states[button] else "released")


last_buttons = 0

set_led(Pin(LED_1_PIN, Pin.OUT), False)
set_led(Pin(LED_2_PIN, Pin.OUT), False)
set_led(Pin(LED_3_PIN, Pin.OUT), False)



while True:
    """Main program loop."""
    
    setup_buttons()
    last_x, last_y = seesaw_device.analog_read(JOYSTICK_X_PIN), seesaw_device.analog_read(JOYSTICK_Y_PIN)
    joystick_threshold = 50  # Adjust threshold as needed
    set_led(Pin(LED_1_PIN, Pin.OUT), True)
    set_led(Pin(LED_2_PIN, Pin.OUT), True)
    set_led(Pin(LED_3_PIN, Pin.OUT), True)
    

    while True:
        current_buttons = read_buttons()

        # Check if button state has changed
        for button in led_states:
            if current_buttons & (1 << button) and not last_buttons & (1 << button):
                handle_button_press(button)

        # Read joystick values
        current_x = seesaw_device.analog_read(JOYSTICK_X_PIN)
        current_y = seesaw_device.analog_read(JOYSTICK_Y_PIN)

        # Check if joystick position has changed significantly
        if abs(current_x - last_x) > joystick_threshold or abs(current_y - last_y) > joystick_threshold:
            print("Joystick moved - X:", current_x, ", Y:", current_y)
            last_x, last_y = current_x, current_y

        # Turn off all LEDs
        set_led(Pin(LED_1_PIN, Pin.OUT), False | led_states[BUTTON_A])
        set_led(Pin(LED_2_PIN, Pin.OUT), False | led_states[BUTTON_B])
        set_led(Pin(LED_3_PIN, Pin.OUT), False | led_states[BUTTON_X])


        # Determine which LED to turn on based on joystick direction
        if current_y < joystick_center_y - joystick_threshold:  # Joystick moved up
            set_led(Pin(LED_1_PIN, Pin.OUT), True)
        elif current_y > joystick_center_y + joystick_threshold:  # Joystick moved down
            set_led(Pin(LED_2_PIN, Pin.OUT), True)
        elif current_x < joystick_center_x - joystick_threshold:  # Joystick moved left
            set_led(Pin(LED_3_PIN, Pin.OUT), True)

        last_buttons = current_buttons
        time.sleep(0.1)  # Delay to prevent overwhelming the output
