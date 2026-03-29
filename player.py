import os
import time
import random
import subprocess
import RPi.GPIO as GPIO

from diode import DiodeController

BUTTON_PIN = 2
SOUNDS_DIR = "/home/pi/sounds"
ERROR_SOUND = os.path.join(SOUNDS_DIR, "error.mp3")
COOLDOWN_SECONDS = 30

GPIO.setmode(GPIO.BCM)
GPIO.setup(BUTTON_PIN, GPIO.IN)

diode = DiodeController()


def play_mp3(path):
    if not os.path.exists(path):
        print(f"Plik nie istnieje: {path}")
        return
    print(f"Odtwarzam: {path}")
    subprocess.Popen(["mpg123", "-q", "-a", "sysdefault:CARD=AUDIO", path])


def play_random_mp3():
    files = [
        f for f in os.listdir(SOUNDS_DIR)
        if f.lower().endswith(".mp3") and f != "error.mp3"
    ]

    if not files:
        print("Brak losowych plików MP3 w katalogu /home/pi/sounds")
        return False

    selected = os.path.join(SOUNDS_DIR, random.choice(files))
    play_mp3(selected)
    return True


def button_pressed():
    return GPIO.input(BUTTON_PIN) == GPIO.HIGH


def wait_for_button_release():
    while button_pressed():
        time.sleep(0.02)


def wait_for_new_press(last_state):
    current_state = button_pressed()
    pressed_now = current_state and not last_state
    return pressed_now, current_state


def run_idle():
    diode.fade_between_colors_step()


def run_cooldown():
    cooldown_end = time.time() + COOLDOWN_SECONDS
    last_state = button_pressed()

    while time.time() < cooldown_end:
        diode.pulse_red_step()

        pressed_now, last_state = wait_for_new_press(last_state)
        if pressed_now:
            play_mp3(ERROR_SOUND)
            diode.blink_red()

        time.sleep(0.02)


def main():
    print("Czekam na zdarzenia... Ctrl+C aby zakończyć.")
    last_state = False

    try:
        while True:
            pressed_now, last_state = wait_for_new_press(last_state)

            if pressed_now:
                if play_random_mp3():
                    wait_for_button_release()
                    run_cooldown()

            else:
                run_idle()
                time.sleep(0.02)

    except KeyboardInterrupt:
        print("Zatrzymano program")

    finally:
        diode.off()
        GPIO.cleanup()


if __name__ == "__main__":
    main()