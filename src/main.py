import pygame
import sys
import time
import random as rnd
import os

from buttons import init_controllers, wait_for_ready
from graphics import (init_screen, init_fonts, draw_all_buttons,
                      draw_scores, draw_background, draw_player_labels,
                      draw_neon_text_center, BLUE, RED, YELLOW,
                      WHITE, GREEN, CYAN, MAGENTA)
from game_logic import countdown, play_round
from sound import init_sound, play_beep, play_win, play_combo, play_bg_music, stop_bg_music
from leds import p1_color, p2_color, combo_flash, win_flash, clear, arena_idle
from graphics import screen_flash, expanding_rings, particle_burst
from leaderboard import save_score
from starfield import Starfield

WIDTH = 2560
HEIGHT = 1600
TOTAL_ROUNDS = 10

state = {
    "p1_score": 0,
    "p2_score": 0,
    "p1_mult": 1.0,
    "p2_mult": 1.0,
    "p1_combo": 0,
    "p2_combo": 0,
    "p1_name": "Player 1",
    "p2_name": "Player 2",
}

starfield = None

def init_starfield():
    global starfield
    if starfield is None:
        starfield = Starfield(WIDTH, HEIGHT, num_stars=180)


def enter_player_names(screen, fonts):
    clock = pygame.time.Clock()
    p1_name = ""
    p2_name = ""
    current_player = 1
    active = True

    while active:
        draw_background(screen, WIDTH, HEIGHT)
        if starfield:
            starfield.update()
            starfield.draw(screen)

        draw_neon_text_center(screen, fonts["large"], "ENTER NAMES", CYAN, WIDTH//2, 300)
        color1 = GREEN if current_player == 1 else WHITE
        draw_neon_text_center(screen, fonts["mid"], f"P1: {p1_name}_", color1, WIDTH//2, 500)
        color2 = GREEN if current_player == 2 else WHITE
        draw_neon_text_center(screen, fonts["mid"], f"P2: {p2_name}_", color2, WIDTH//2, 620)
        draw_neon_text_center(screen, fonts["small"],
                             "Type name + Press WHITE button to continue", WHITE, WIDTH//2, 850)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    if current_player == 1:
                        current_player = 2
                    else:
                        active = False
                elif event.key == pygame.K_BACKSPACE:
                    if current_player == 1:
                        p1_name = p1_name[:-1]
                    else:
                        p2_name = p2_name[:-1]
                else:
                    if current_player == 1:
                        p1_name += event.unicode
                    else:
                        p2_name += event.unicode

            if event.type == pygame.JOYBUTTONDOWN and event.button == 0:
                if current_player == 1:
                    current_player = 2
                else:
                    active = False
        clock.tick(30)

    return p1_name.strip() or "Player 1", p2_name.strip() or "Player 2"


def show_rematch_screen(screen, fonts):
    clock = pygame.time.Clock()
    selected = 0

    while True:
        draw_background(screen, WIDTH, HEIGHT)
        if starfield:
            starfield.update()
            starfield.draw(screen)

        draw_neon_text_center(screen, fonts["large"], "PLAY AGAIN?", CYAN, WIDTH//2, 500)
        yes_color = GREEN if selected == 0 else (100, 100, 100)
        no_color = RED if selected == 1 else (100, 100, 100)

        draw_neon_text_center(screen, fonts["mid"], "YES", yes_color, WIDTH//2 - 200, 700)
        draw_neon_text_center(screen, fonts["mid"], "NO", no_color, WIDTH//2 + 200, 700)
        draw_neon_text_center(screen, fonts["small"],
                             "Press WHITE button to select", WHITE, WIDTH//2, 900)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.JOYBUTTONDOWN:
                if event.button == 0:
                    return selected == 0
                if event.button in [1, 2, 3]:
                    selected = 1 - selected
        clock.tick(60)


def show_start_screen(screen, fonts):
    import math
    clock = pygame.time.Clock()
    particles = []
    start = time.time()
    p1_ready = False
    p2_ready = False

    while not (p1_ready and p2_ready):
        elapsed = time.time() - start
        draw_background(screen, WIDTH, HEIGHT)

        if rnd.random() < 0.3:
            particles.append([rnd.randint(0, WIDTH), HEIGHT + 10,
                             rnd.uniform(-0.5, 0.5), rnd.uniform(-3, -1),
                             rnd.choice([CYAN, MAGENTA, BLUE, RED, YELLOW]),
                             rnd.randint(2, 5)])

        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        for p in particles:
            p[0] += p[2]
            p[1] += p[3]
            pygame.draw.circle(overlay, (p[4][0], p[4][1], p[4][2], 120),
                              (int(p[0]), int(p[1])), p[5])
        particles[:] = [p for p in particles if p[1] > -10]
        screen.blit(overlay, (0, 0))

        wave1 = math.sin(elapsed * 2) * 15
        wave2 = math.sin(elapsed * 2 + 1) * 15
        draw_neon_text_center(screen, fonts["huge"], "REACTION", CYAN,
                             WIDTH//2, 320 + int(wave1))
        draw_neon_text_center(screen, fonts["huge"], "ARENA", MAGENTA,
                             WIDTH//2, 520 + int(wave2))
        draw_neon_text_center(screen, fonts["tiny"], "THE ULTIMATE 2-PLAYER REFLEX BATTLE",
                             WHITE, WIDTH//2, 680)

        if int(elapsed * 1.5) % 2 == 0:
            draw_neon_text_center(screen, fonts["small"],
                                 "PRESS WHITE BUTTON TO START", GREEN, WIDTH//2, 850)

        # === PLAYER 1 BOX (LEFT) ===
        p1_box_color = GREEN if p1_ready else (60, 60, 80)
        p1_text = "READY!" if p1_ready else "WAITING..."
        pygame.draw.rect(screen, (10, 10, 25), (WIDTH//4 - 200, 1000, 400, 120), border_radius=15)
        pygame.draw.rect(screen, p1_box_color, (WIDTH//4 - 200, 1000, 400, 120), 3, border_radius=15)
        draw_neon_text_center(screen, fonts["tiny"], "PLAYER 1", BLUE, WIDTH//4, 1035)
        draw_neon_text_center(screen, fonts["small"], p1_text, p1_box_color, WIDTH//4, 1085)

        # === PLAYER 2 BOX (RIGHT) ===
        p2_box_color = GREEN if p2_ready else (60, 60, 80)
        p2_text = "READY!" if p2_ready else "WAITING..."
        pygame.draw.rect(screen, (10, 10, 25), (3*WIDTH//4 - 200, 1000, 400, 120), border_radius=15)
        pygame.draw.rect(screen, p2_box_color, (3*WIDTH//4 - 200, 1000, 400, 120), 3, border_radius=15)
        draw_neon_text_center(screen, fonts["tiny"], "PLAYER 2", RED, 3*WIDTH//4, 1035)
        draw_neon_text_center(screen, fonts["small"], p2_text, p2_box_color, 3*WIDTH//4, 1085)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.JOYBUTTONDOWN and event.button == 0:
                if event.joy == 0:
                    p1_ready = True
                elif event.joy == 1:
                    p2_ready = True

        clock.tick(60)


def show_winner(screen, fonts, state):
    import math

    # Get the actual names from state (with fallback)
    p1_name = state.get("p1_name", "Player 1")
    p2_name = state.get("p2_name", "Player 2")

    if state["p1_score"] > state["p2_score"]:
        winner = 1
        wcolor = BLUE
        wtext = p1_name.upper()
        p1_color()
    elif state["p2_score"] > state["p1_score"]:
        winner = 2
        wcolor = RED
        wtext = p2_name.upper()
        p2_color()
    else:
        winner = 0
        wcolor = YELLOW
        wtext = "DRAW"

    play_win(winner)

    # Save with correct names
    save_score(p1_name, p2_name, state["p1_score"], state["p2_score"], winner)

    clock = pygame.time.Clock()
    fireworks = []
    start = time.time()

    while time.time() - start < 6:
        elapsed = time.time() - start
        draw_background(screen, WIDTH, HEIGHT)
        if starfield:
            starfield.update()
            starfield.draw(screen)

        if rnd.random() < 0.12 and winner > 0:
            fx = rnd.randint(WIDTH//6, 5*WIDTH//6)
            fy = rnd.randint(HEIGHT//6, HEIGHT//2)
            parts = []
            for i in range(40):
                ang = rnd.uniform(0, 6.28)
                spd = rnd.uniform(2, 10)
                c = rnd.choice([wcolor, WHITE, YELLOW, CYAN, MAGENTA])
                parts.append([fx, fy, math.cos(ang)*spd, math.sin(ang)*spd, 255, c])
            fireworks.append(parts)

        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        for fw in fireworks:
            for p in fw:
                p[0] += p[2]
                p[1] += p[3]
                p[3] += 0.15
                p[4] = max(0, p[4] - 4)
                if p[4] > 0:
                    pygame.draw.circle(overlay, (p[5][0], p[5][1], p[5][2], int(p[4])),
                                      (int(p[0]), int(p[1])), 4)
        fireworks = [fw for fw in fireworks if any(p[4] > 0 for p in fw)]
        screen.blit(overlay, (0, 0))

        if winner > 0:
            draw_neon_text_center(screen, fonts["huge"], wtext, wcolor, WIDTH//2, HEIGHT//2 - 200)
            draw_neon_text_center(screen, fonts["large"], "WINS!", wcolor, WIDTH//2, HEIGHT//2 - 40)
            crown_y = HEIGHT//2 - 330 + int(math.sin(elapsed * 3) * 15)
            cw = 60
            cx = WIDTH//2
            pts = [(cx-cw, crown_y+40), (cx-cw, crown_y), (cx-cw//2, crown_y+20),
                   (cx, crown_y-10), (cx+cw//2, crown_y+20), (cx+cw, crown_y),
                   (cx+cw, crown_y+40)]
            pygame.draw.polygon(screen, YELLOW, pts)
            pygame.draw.polygon(screen, (255, 255, 255), pts, 3)
        else:
            draw_neon_text_center(screen, fonts["huge"], "DRAW!", YELLOW, WIDTH//2, HEIGHT//2 - 150)

        reveal = min(1.0, max(0, (elapsed - 1.0) / 1.5))
        s1 = int(state["p1_score"] * reveal)
        s2 = int(state["p2_score"] * reveal)
        draw_neon_text_center(screen, fonts["mid"],
                             f"{p1_name}: {s1}", BLUE, WIDTH//2 - 300, HEIGHT//2 + 200)
        draw_neon_text_center(screen, fonts["mid"],
                             f"{p2_name}: {s2}", RED, WIDTH//2 + 300, HEIGHT//2 + 200)
        draw_neon_text_center(screen, fonts["small"], "VS", WHITE, WIDTH//2, HEIGHT//2 + 200)

        pygame.display.flip()
        clock.tick(60)

    win_flash()

def main():
    os.environ["SDL_AUDIODRIVER"] = "pulse"

    pygame.init()
    screen = init_screen(WIDTH, HEIGHT)
    fonts = init_fonts()
    p1, p2 = init_controllers()
    p1, p2 = init_controllers()
    # Swap players (fix wrong button layout)
    p1, p2 = p2, p1
    init_sound()
    init_starfield()

    while True:
        show_start_screen(screen, fonts)

        p1_name, p2_name = enter_player_names(screen, fonts)

        # Save names into state
        state["p1_name"] = p1_name
        state["p2_name"] = p2_name

        bg = play_bg_music()
        arena_idle()
        countdown(screen, fonts, draw_all_buttons, draw_scores, state)
        winner, p1_hits, p2_hits = play_round(
            screen, fonts, p1, p2, draw_all_buttons, draw_scores, state)
        stop_bg_music(bg)

        show_winner(screen, fonts, state)
        clear()

        play_again = show_rematch_screen(screen, fonts)

        if not play_again:
            break

        # Reset for next match
        state["p1_score"] = 0
        state["p2_score"] = 0
        state["p1_mult"] = 1.0
        state["p2_mult"] = 1.0
        state["p1_combo"] = 0
        state["p2_combo"] = 0

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
