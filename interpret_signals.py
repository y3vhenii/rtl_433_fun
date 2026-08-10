import subprocess
import json
from gpiozero import LED
from time import sleep

remote_id = 26872
button_a = "8d1f1d"
button_b = "4d1f1d"
button_d = "1d1f1d"
#button_c = ?

# LEDs tied to their GPIO pin
redLed = LED(17)
yellowLed = LED(18)
greenLed = LED(22)
blueLed = LED(23)

def flashLED(color, duration=1):
	if color.lower() == "blue":
		blueLed.on()
		sleep(duration)
		blueLed.off()
	elif color.lower() == "red":
		redLed.on()
		sleep(duration)
		redLed.off()
	elif color.lower() == "yellow":
		yellowLed.on()
		sleep(duration)
		yellowLed.off()
	elif color.lower() == "green":
		greenLed.on()
		sleep(duration)
		greenLed.off()
	else:
		print("Error: Unknown color specified")

process = subprocess.Popen(
        ["rtl_433", "-F", "json"],
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        text=True,
        bufsize=1
)

for line in process.stdout:
	try:
		data = json.loads(line)
		if data["id"] == remote_id:
			if data["code"] == button_a:
				print("Someone pressed button A on remote")
				flashLED("blue")
			elif data["code"] == button_b:
				print("Someone pressed button B on remote")
				flashLED("yellow")
			elif data["code"] == button_d:
				print("Someone pressed button D on remote")
				flashLED("green")
			else:
				print("Someone pressed button C on remote")
				flashLED("red")

	except json.JSONDecodeError:
		pass
