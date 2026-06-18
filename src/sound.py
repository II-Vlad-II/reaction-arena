import pygame
import os
import numpy as np

# Fix for Raspberry Pi 5 audio
os.environ["SDL_AUDIODRIVER"] = "pulse"

SAMPLE_RATE = 44100

def make_sound(frequencies, duration, volume=0.5, fade=True):
    samples = np.zeros(int(SAMPLE_RATE * duration / 1000))
    t = np.arange(len(samples)) / SAMPLE_RATE
    for freq in frequencies:
        samples += np.sin(2 * np.pi * freq * t)
    samples = samples / len(frequencies)
    if fade:
        fade_len = min(len(samples) // 4, 2000)
        samples[-fade_len:] *= np.linspace(1, 0, fade_len)
    samples = (samples * volume * 32767).astype(np.int16)
    stereo = np.column_stack([samples, samples])
    return pygame.sndarray.make_sound(stereo)

def make_sweep(start_freq, end_freq, duration, volume=0.5):
    num_samples = int(SAMPLE_RATE * duration / 1000)
    t = np.arange(num_samples) / SAMPLE_RATE
    freqs = np.linspace(start_freq, end_freq, num_samples)
    samples = np.sin(2 * np.pi * freqs * t)
    fade_len = min(num_samples // 4, 2000)
    samples[-fade_len:] *= np.linspace(1, 0, fade_len)
    samples = (samples * volume * 32767).astype(np.int16)
    stereo = np.column_stack([samples, samples])
    return pygame.sndarray.make_sound(stereo)

def init_sound():
    try:
        pygame.mixer.pre_init(frequency=SAMPLE_RATE, size=-16, channels=2, buffer=512)
        pygame.mixer.init()
        print("✅ Audio initialized successfully with PulseAudio")
    except Exception as e:
        print("⚠️ Audio init failed:", e)
        pygame.mixer.init()

def play_beep():
    sound = make_sweep(400, 900, 150, 0.4)
    sound.play()

def play_win(winner=0):
    try:
        if winner == 1:
            snd = pygame.mixer.Sound('assets/p1_wins.mp3')
        elif winner == 2:
            snd = pygame.mixer.Sound('assets/p2_wins.mp3')
        else:
            snd = pygame.mixer.Sound('assets/draw.mp3')
        snd.play()
    except Exception as e:
        print("Sound play error:", e)

def play_combo():
    sound = make_sweep(600, 1400, 200, 0.3)
    sound.play()

def play_countdown():
    sound = make_sound([440], 100, 0.3)
    sound.play()

def play_go():
    sound = make_sweep(300, 1200, 300, 0.5)
    sound.play()

def play_too_slow():
    sound = make_sweep(600, 150, 400, 0.4)
    sound.play()

def play_bg_music():
    try:
        pygame.mixer.music.load('assets/arcade_bg.mp3')
        pygame.mixer.music.set_volume(0.35)
        pygame.mixer.music.play(loops=-1)
        return True
    except Exception as e:
        print("Music error:", e)
        return False

def stop_bg_music(music):
    try:
        pygame.mixer.music.fadeout(800)
    except Exception:
        pass
