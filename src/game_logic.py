import random
import time
import pygame
from graphics import draw_background, draw_player_labels, YELLOW, GREEN, RED, WHITE, CYAN, MAGENTA, BLUE
from graphics import draw_neon_text_center

GAME_TIME = 15.0

def countdown(screen, fonts, draw_all_buttons, draw_scores, state):
    WIDTH  = screen.get_width()
    HEIGHT = screen.get_height()

    for i in range(3, 0, -1):
        draw_background(screen, WIDTH, HEIGHT)
        draw_all_buttons(screen, fonts)
        draw_scores(screen, fonts, state["p1_score"], state["p2_score"], state["p1_mult"], state["p2_mult"], WIDTH)
        draw_neon_text_center(screen, fonts["huge"], str(i), YELLOW, WIDTH//2, HEIGHT//2)
        pygame.display.flip()
        from sound import play_countdown
        play_countdown()
        time.sleep(1)

    draw_background(screen, WIDTH, HEIGHT)
    draw_all_buttons(screen, fonts)
    draw_scores(screen, fonts, state["p1_score"], state["p2_score"], state["p1_mult"], state["p2_mult"], WIDTH)
    draw_neon_text_center(screen, fonts["huge"], "GO!", GREEN, WIDTH//2, HEIGHT//2)
    pygame.display.flip()
    from sound import play_go
    play_go()
    time.sleep(0.5)

def hits_needed(total_hits):
    # Early game: 3 correct hits = +1 second. Later it costs more.
    if total_hits < 30:
        return 3
    elif total_hits < 60:
        return 4
    else:
        return 5

def ring_duration(hits):
    # Speed increases 0.07s per hit, capped at level 22 (hit 21)
    return max(2.0 - 21 * 0.07, 2.0 - hits * 0.07)

def play_round(screen, fonts, p1, p2, draw_all_buttons, draw_scores, state):
    import math as m
    WIDTH = screen.get_width()
    HEIGHT = screen.get_height()
    clock = pygame.time.Clock()

    p1_hits = 0
    p2_hits = 0
    p1_time = GAME_TIME
    p2_time = GAME_TIME
    p1_target = random.randint(1, 4)
    p2_target = random.randint(1, 4)
    p1_ring_start = time.perf_counter()
    p2_ring_start = time.perf_counter()
    p1_progress = 0
    p2_progress = 0
    p1_flash = ""
    p2_flash = ""
    p1_flash_t = 0
    p2_flash_t = 0
    p1_flash_c = GREEN
    p2_flash_c = GREEN
    last_frame = time.perf_counter()

    while p1_time > 0 or p2_time > 0:
        now = time.perf_counter()
        dt = now - last_frame
        last_frame = now

        if p1_time > 0:
            p1_time = max(0, p1_time - dt)
        if p2_time > 0:
            p2_time = max(0, p2_time - dt)

        # Ring percentages - individual per player
        p1_dur = ring_duration(p1_hits)
        p2_dur = ring_duration(p2_hits)
        p1_ring = max(0, 1.0 - (now - p1_ring_start) / p1_dur) if p1_time > 0 else 0
        p2_ring = max(0, 1.0 - (now - p2_ring_start) / p2_dur) if p2_time > 0 else 0

        # Ring expired = missed = lose 1 second, new colour
        if p1_time > 0 and p1_ring <= 0:
            p1_time = max(0, p1_time - 1.0)
            p1_flash = "-1 SECOND!"
            p1_flash_c = RED
            p1_flash_t = 0.8
            new = random.randint(1, 4)
            while new == p1_target:
                new = random.randint(1, 4)
            p1_target = new
            p1_ring_start = now
        if p2_time > 0 and p2_ring <= 0:
            p2_time = max(0, p2_time - 1.0)
            p2_flash = "-1 SECOND!"
            p2_flash_c = RED
            p2_flash_t = 0.8
            new = random.randint(1, 4)
            while new == p2_target:
                new = random.randint(1, 4)
            p2_target = new
            p2_ring_start = now

        draw_background(screen, WIDTH, HEIGHT)

        p1_act = p1_target if p1_time > 0 else -1
        p2_act = p2_target if p2_time > 0 else -1
        draw_all_buttons(screen, fonts, p1_active=p1_act, p2_active=p2_act,
                        ring_pct=p1_ring, ring_pct2=p2_ring)
        draw_scores(screen, fonts, state["p1_score"], state["p2_score"], state["p1_mult"], state["p2_mult"], WIDTH)

        # Timers
        t1_color = CYAN if p1_time > 5 else RED
        t2_color = CYAN if p2_time > 5 else RED
        if p1_time > 0:
            draw_neon_text_center(screen, fonts["mid"], str(int(p1_time + 1)) + "s", t1_color, 300, 300)
        else:
            draw_neon_text_center(screen, fonts["mid"], "TIME UP", RED, 300, 300)
        if p2_time > 0:
            draw_neon_text_center(screen, fonts["mid"], str(int(p2_time + 1)) + "s", t2_color, WIDTH - 300, 300)
        else:
            draw_neon_text_center(screen, fonts["mid"], "TIME UP", RED, WIDTH - 300, 300)

        draw_neon_text_center(screen, fonts["small"], str(p1_hits) + " HITS", WHITE, 300, 380)
        draw_neon_text_center(screen, fonts["small"], str(p2_hits) + " HITS", WHITE, WIDTH - 300, 380)

        # Speed level indicator
        draw_neon_text_center(screen, fonts["tiny"], "SPEED LV " + str(min(22, p1_hits + 1)), MAGENTA, 300, 450)
        draw_neon_text_center(screen, fonts["tiny"], "SPEED LV " + str(min(22, p2_hits + 1)), MAGENTA, WIDTH - 300, 450)

        # Bonus progress bars
        if p1_time > 0:
            need1 = hits_needed(p1_hits)
            draw_neon_text_center(screen, fonts["tiny"],
                "BONUS: " + str(p1_progress) + "/" + str(need1), GREEN, 300, 490)
        if p2_time > 0:
            need2 = hits_needed(p2_hits)
            draw_neon_text_center(screen, fonts["tiny"],
                "BONUS: " + str(p2_progress) + "/" + str(need2), GREEN, WIDTH - 300, 490)

        # Flash messages
        if p1_flash_t > 0:
            draw_neon_text_center(screen, fonts["small"], p1_flash, p1_flash_c, 300, 520)
            p1_flash_t -= dt
        if p2_flash_t > 0:
            draw_neon_text_center(screen, fonts["small"], p2_flash, p2_flash_c, WIDTH - 300, 520)
            p2_flash_t -= dt

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.JOYBUTTONDOWN:
                if event.joy == 0 and p1_time > 0:
                    if event.button == p1_target:
                        from sound import play_beep
                        play_beep()
                        p1_hits += 1
                        p1_progress += 1
                        state["p1_score"] += 100
                        need = hits_needed(p1_hits)
                        if p1_progress >= need:
                            p1_progress = 0
                            p1_time += 1.0
                            p1_flash = "+1 SECOND!"
                            p1_flash_c = GREEN
                            p1_flash_t = 0.6
                        new = random.randint(1, 4)
                        while new == p1_target:
                            new = random.randint(1, 4)
                        p1_target = new
                        p1_ring_start = time.perf_counter()
                    elif event.button >= 1 and event.button <= 4:
                        state["p1_score"] = max(0, state["p1_score"] - 50)
                elif event.joy == 1 and p2_time > 0:
                    if event.button == p2_target:
                        from sound import play_beep
                        play_beep()
                        p2_hits += 1
                        p2_progress += 1
                        state["p2_score"] += 100
                        need = hits_needed(p2_hits)
                        if p2_progress >= need:
                            p2_progress = 0
                            p2_time += 1.0
                            p2_flash = "+1 SECOND!"
                            p2_flash_c = GREEN
                            p2_flash_t = 0.6
                        new = random.randint(1, 4)
                        while new == p2_target:
                            new = random.randint(1, 4)
                        p2_target = new
                        p2_ring_start = time.perf_counter()
                    elif event.button >= 1 and event.button <= 4:
                        state["p2_score"] = max(0, state["p2_score"] - 50)

        clock.tick(60)

    if p1_hits > p2_hits:
        winner = 1
    elif p2_hits > p1_hits:
        winner = 2
    else:
        winner = 0

    return winner, p1_hits, p2_hits
