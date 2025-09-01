# multicore_mq_lcd.py
from machine import Pin, ADC, I2C
import utime, _thread
from i2c_lcd import I2cLcd

# --- Setup ---
led = Pin(15, Pin.OUT)
mq_sensor = ADC(Pin(26))  # MQ sensor analog output

i2c = I2C(0, sda=Pin(0), scl=Pin(1), freq=400000)
lcd = I2cLcd(i2c, 0x27, 2, 16)  # Change 0x27 if your LCD uses another I2C address

# --- Core 1 Task: Blink LED ---
def blink_led():
    while True:
        led.toggle()
        utime.sleep(0.5)  # 500 ms blink

# --- Core 0 Task: Read MQ sensor + Display ---
def read_mq_sensor():
    while True:
        raw_value = mq_sensor.read_u16()   # 16-bit ADC value
        voltage = (raw_value / 65535.0) * 3.3  # Convert to volts
        lcd.clear()
        lcd.putstr("MQ Value: {}".format(raw_value))
        lcd.move_to(0, 1)
        lcd.putstr("Volt: {:.2f} V".format(voltage))
        utime.sleep(1)

# Start LED blinking on 2nd core
_thread.start_new_thread(blink_led, ())

# Run MQ sensor + LCD on main core
read_mq_sensor()

