# Reaction Arena

A two-player IoT arcade reaction game built on Raspberry Pi 5 for the CMP213 Internet of Things module (FdSc Computing).

## Features

- Two-player survival mode with individual 15-second timers
- Shrinking ring mechanic — press the correct colour before the ring disappears
- Speed escalates with every correct hit up to level 22
- Scaling bonus system (3 hits → 4 hits → 5 hits for +1 second)
- WS2812 LED strip synced to game events (half red / half blue, winning side flickers)
- Sound effects generated mathematically with numpy + real MP3 victory voice
- Online leaderboard accessible from anywhere via Cloudflare tunnel
- Built into a hand-built wooden arcade cabinet with diffuser panel

## Hardware

- Raspberry Pi 5 (16GB) with active cooler and NVMe SSD
- 10 LED arcade buttons (5 per player) wired through 2 USB encoders
- WS2812E LED strip (60 LEDs/m) controlled over SPI
- TDA7297 amplifier with 2 speakers
- USB DAC for audio output
- Arzopa Z1RC portable monitor
- 850W ATX power supply

## Software stack

- Python 3.13 + Pygame
- Flask + SQLite for the leaderboard
- numpy for sound synthesis
- rpi5-ws2812 for LED control
- Cloudflare quick tunnel for public access
- systemd for auto-start on boot

## Running the game
cd src
sudo python3 main.py
## File structure

- `src/main.py` — entry point, screens, game flow
- `src/buttons.py` — USB encoder input
- `src/graphics.py` — neon visuals and HUD
- `src/game_logic.py` — survival round logic
- `src/sound.py` — audio synthesis and playback
- `src/leds.py` — WS2812 control over SPI
- `src/leaderboard.py` — Flask web server + SQLite
- `src/starfield.py` — animated background

## Author

Built by Vlad as a CMP213 Internet of Things module project, June 2026.
