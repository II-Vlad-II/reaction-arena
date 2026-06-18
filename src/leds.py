import time

try:
    from rpi5_ws2812.ws2812 import WS2812SpiDriver, Color
    LED_COUNT = 60
    HALF = LED_COUNT // 2
    strip = WS2812SpiDriver(
        spi_bus=0,
        spi_device=0,
        led_count=LED_COUNT
    ).get_strip()
    LED_AVAILABLE = True
except Exception:
    LED_AVAILABLE = False
    print("LED strip not available, skipping")

def set_all(r, g, b):
    if not LED_AVAILABLE:
        return
    strip.set_all_pixels(Color(r, g, b))
    strip.show()

def set_half(side, r, g, b):
    if not LED_AVAILABLE:
        return
    if side == 1:
        for i in range(HALF, LED_COUNT):
            strip.set_pixel_color(i, Color(r, g, b))
    else:
        for i in range(0, HALF):
            strip.set_pixel_color(i, Color(r, g, b))
    strip.show()

def arena_idle():
    if not LED_AVAILABLE:
        return
    for i in range(0, HALF):
        strip.set_pixel_color(i, Color(255, 50, 50))
    for i in range(HALF, LED_COUNT):
        strip.set_pixel_color(i, Color(50, 100, 255))
    strip.show()

def clear():
    set_all(0, 0, 0)

def p1_color():
    if not LED_AVAILABLE:
        return
    for i in range(0, HALF):
        strip.set_pixel_color(i, Color(0, 0, 0))
    strip.show()
    for f in range(5):
        set_half(1, 50, 100, 255)
        time.sleep(0.12)
        set_half(1, 0, 0, 0)
        time.sleep(0.08)
    set_half(1, 50, 100, 255)

def p2_color():
    if not LED_AVAILABLE:
        return
    for i in range(HALF, LED_COUNT):
        strip.set_pixel_color(i, Color(0, 0, 0))
    strip.show()
    for f in range(5):
        set_half(2, 255, 50, 50)
        time.sleep(0.12)
        set_half(2, 0, 0, 0)
        time.sleep(0.08)
    set_half(2, 255, 50, 50)

def combo_flash():
    colors = [(255,0,0),(255,230,0),(0,255,0),(0,100,255),(255,0,200)]
    for c in colors:
        set_all(c[0], c[1], c[2])
        time.sleep(0.1)
    arena_idle()

def win_flash():
    colors = [(255,0,0),(255,130,0),(255,255,0),(0,255,0),(0,100,255),(150,0,255)]
    for j in range(3):
        for c in colors:
            set_all(c[0], c[1], c[2])
            time.sleep(0.08)

def round_color(target):
    arena_idle()
