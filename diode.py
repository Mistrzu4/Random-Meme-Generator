from rpi_ws281x import PixelStrip, Color
import time

LED_COUNT = 7
LED_PIN = 18
LED_FREQ_HZ = 800000
LED_DMA = 10
LED_BRIGHTNESS = 128
LED_INVERT = False
LED_CHANNEL = 0


class DiodeController:
    def __init__(self):
        self.strip = PixelStrip(
            LED_COUNT,
            LED_PIN,
            LED_FREQ_HZ,
            LED_DMA,
            LED_INVERT,
            LED_BRIGHTNESS,
            LED_CHANNEL
        )
        self.strip.begin()

        self.idle_colors = [
            (0, 0, 255),      # blue
            (0, 255, 0),      # green
            (0, 255, 255),    # cyan
            (255, 255, 255),  # white
        ]

        self.idle_color_index = 0
        self.idle_step = 0
        self.idle_steps = 100

        self.pulse_step = 0
        self.pulse_steps = 50

    def set_all(self, r, g, b):
        for i in range(self.strip.numPixels()):
            self.strip.setPixelColor(i, Color(r, g, b))
        self.strip.show()

    def off(self):
        self.set_all(0, 0, 0)

    def fade_between_colors_step(self):
        c1 = self.idle_colors[self.idle_color_index]
        c2 = self.idle_colors[(self.idle_color_index + 1) % len(self.idle_colors)]

        r1, g1, b1 = c1
        r2, g2, b2 = c2

        t = self.idle_step / self.idle_steps
        r = int(r1 + (r2 - r1) * t)
        g = int(g1 + (g2 - g1) * t)
        b = int(b1 + (b2 - b1) * t)

        self.set_all(r, g, b)

        self.idle_step += 1
        if self.idle_step > self.idle_steps:
            self.idle_step = 0
            self.idle_color_index = (self.idle_color_index + 1) % len(self.idle_colors)

    def pulse_red_step(self):
        phase = self.pulse_step / self.pulse_steps

        if phase <= 1:
            brightness = int(255 * phase)
        else:
            brightness = int(255 * (2 - phase))

        self.set_all(brightness, 0, 0)

        self.pulse_step += 1
        if self.pulse_step > self.pulse_steps * 2:
            self.pulse_step = 0

    def blink_red(self, times=6, interval=0.15):
        for _ in range(times):
            self.set_all(255, 0, 0)
            time.sleep(interval)
            self.off()
            time.sleep(interval)