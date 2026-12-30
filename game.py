import math
import random
import sys
import pygame

from bonus import (
    APPLE_COLORS,
    BONUS_GRID_SIZE,
    BONUS_START_CELL,
    WORM_THEME,
    WormBurrowBackground,
    apply_bonus_move,
    draw_apple_icon,
    draw_bonus_board,
    draw_phrase_slots,
    draw_secret_vault,
    get_vault_slot_rects,
    is_bonus_solved,
)
from levels import LEVELS
from logic import apply_move, find_start_cell, is_solved
from themes import BackgroundAnimator, THEMES

WINDOW_WIDTH = 960
WINDOW_HEIGHT = 700
BOARD_SIZE = 444
BOARD_X = (WINDOW_WIDTH - BOARD_SIZE) // 2
BOARD_Y = 126
FPS = 60

UI_FONT = "bahnschrift,trebuchetms,arial"
MONO_FONT = "consolas,couriernew"


class WinParticle:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(2.0, 6.5)
        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed - random.uniform(1.0, 2.5)
        self.size = random.uniform(3.0, 5.5)
        self.color = color
        self.life = random.randint(30, 55)
        self.max_life = self.life

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.12
        self.life -= 1
        self.size = max(0.5, self.size * 0.96)


def get_next_target_number(path, level):
    numbers = level["numbers"]
    last_num = 0
    for cell in path:
        if cell in numbers:
            last_num = numbers[cell]
    return last_num + 1


def pixel_to_cell(pos, grid_size):
    mx, my = pos
    if not (BOARD_X <= mx < BOARD_X + BOARD_SIZE and BOARD_Y <= my < BOARD_Y + BOARD_SIZE):
        return None
    cell_size = BOARD_SIZE / grid_size
    col = int((mx - BOARD_X) // cell_size)
    row = int((my - BOARD_Y) // cell_size)
    return (row, col)


def cell_center(cell, grid_size):
    row, col = cell
    cell_size = BOARD_SIZE / grid_size
    cx = BOARD_X + (col + 0.5) * cell_size
    cy = BOARD_Y + (row + 0.5) * cell_size
    return (int(cx), int(cy))


def draw_translucent_rect(screen, rect, rgba, border_color=None, radius=12):
    surf = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
    pygame.draw.rect(surf, rgba, surf.get_rect(), border_radius=radius)
    if border_color:
        pygame.draw.rect(surf, border_color, surf.get_rect(), width=1, border_radius=radius)
    screen.blit(surf, rect.topleft)


def draw_button(screen, rect, label, font, mouse_pos, theme, highlight=False, apple_color=None):
    is_hover = rect.collidepoint(mouse_pos)
    if highlight:
        fill = theme["accent"] if is_hover else theme["path"]
        border = theme["core"]
        tcol = theme["node_visited_text"]
    else:
        fill = theme["cell_visited"] if is_hover else theme["panel_bg"]
        border = theme["panel_border"]
        tcol = theme["text_main"]

    pygame.draw.rect(screen, fill, rect, border_radius=10)
    pygame.draw.rect(screen, border, rect, width=2 if is_hover else 1, border_radius=10)
    if apple_color is not None:
        draw_apple_icon(screen, (rect.x + 20, rect.centery + 1), 8, apple_color)
        text_surf = font.render(label, True, tcol)
        screen.blit(text_surf, text_surf.get_rect(midleft=(rect.x + 36, rect.centery)))
    else:
        text_surf = font.render(label, True, tcol)
        screen.blit(text_surf, text_surf.get_rect(center=rect.center))


def draw_board(screen, level, level_index, path, solved, solved_count, is_last_level, fonts, num_fonts, theme, pulse_val):
    grid_size = level["grid_size"]
    numbers = level["numbers"]
    cell_size = BOARD_SIZE / grid_size
    pad = max(2, int(cell_size * 0.055))

    shadow_rect = pygame.Rect(BOARD_X - 8, BOARD_Y - 4, BOARD_SIZE + 24, BOARD_SIZE + 24)
    shadow_alpha = 65 if theme["is_light"] else 145
    draw_translucent_rect(screen, shadow_rect, (0, 0, 0, shadow_alpha), radius=20)

    board_rect = pygame.Rect(BOARD_X - 12, BOARD_Y - 12, BOARD_SIZE + 24, BOARD_SIZE + 24)
    pygame.draw.rect(screen, theme["panel_bg"], board_rect, border_radius=18)
    pygame.draw.rect(screen, theme["panel_border"], board_rect, width=2, border_radius=18)

    visited_set = set(path)
    for row in range(grid_size):
        for col in range(grid_size):
            x = BOARD_X + col * cell_size + pad
            y = BOARD_Y + row * cell_size + pad
            w = cell_size - 2 * pad
            h = cell_size - 2 * pad
            rect = pygame.Rect(int(x), int(y), int(w), int(h))

            fill = theme["cell_visited"] if (row, col) in visited_set else theme["cell_bg"]
            pygame.draw.rect(screen, fill, rect, border_radius=max(6, int(cell_size * 0.14)))
            pygame.draw.rect(screen, theme["cell_border"], rect, width=1, border_radius=max(6, int(cell_size * 0.14)))

    main_color = theme["path"]
    core_color = theme["core"]
    ribbon_width = max(12, int(cell_size * 0.34))
    core_width = max(4, int(ribbon_width * 0.28))

    if len(path) >= 2:
        points = [cell_center(c, grid_size) for c in path]
        pygame.draw.lines(screen, main_color, False, points, ribbon_width)
        pygame.draw.lines(screen, core_color, False, points, core_width)
        for pt in points:
            pygame.draw.circle(screen, main_color, pt, ribbon_width // 2)
            pygame.draw.circle(screen, core_color, pt, core_width // 2)
    elif len(path) == 1:
        pt = cell_center(path[0], grid_size)
        pygame.draw.circle(screen, main_color, pt, ribbon_width // 2)

    if path and not solved:
        head = cell_center(path[-1], grid_size)
        pygame.draw.circle(screen, (255, 255, 255), head, max(5, ribbon_width // 3), width=2)

    next_target = get_next_target_number(path, level)
    node_radius = max(14, int(cell_size * 0.29))
    num_font_size = max(15, int(cell_size * 0.32))
    if num_font_size not in num_fonts:
        num_fonts[num_font_size] = pygame.font.SysFont(MONO_FONT, num_font_size, bold=True)
    num_font = num_fonts[num_font_size]

    for cell, num in numbers.items():
        center = cell_center(cell, grid_size)
        is_visited = cell in visited_set

        if is_visited:
            node_fill = theme["path"]
            text_color = theme["node_visited_text"]
        else:
            node_fill = theme["node_idle"]
            text_color = theme["node_idle_text"]

        if not solved and num == next_target:
            pulse_radius = node_radius + 4 + int(math.sin(pulse_val) * 3)
            pygame.draw.circle(screen, theme["ring"], center, pulse_radius, width=3)

        pygame.draw.circle(screen, node_fill, center, node_radius)
        outline_col = theme["text_main"] if not is_visited else theme["core"]
        pygame.draw.circle(screen, outline_col, center, node_radius, width=2)

        label = num_font.render(str(num), True, text_color)
        screen.blit(label, label.get_rect(center=center))

    if solved:
        overlay_y = BOARD_Y + (BOARD_SIZE - 126) // 2
        banner_rect = pygame.Rect(BOARD_X + 18, overlay_y, BOARD_SIZE - 36, 126)
        draw_translucent_rect(screen, banner_rect, (15, 23, 42, 235), border_color=theme["accent"], radius=14)

        title = fonts["big"].render("Solved!", True, theme["core"])
        screen.blit(title, title.get_rect(center=(WINDOW_WIDTH // 2, overlay_y + 36)))

        draw_apple_icon(screen, (WINDOW_WIDTH // 2 - 92, overlay_y + 74), 10, APPLE_COLORS[level_index])
        apple_msg = fonts["small"].render(f"Apple #{level_index + 1} Earned ({solved_count}/{len(LEVELS)})", True, (254, 240, 138))
        screen.blit(apple_msg, apple_msg.get_rect(midleft=(WINDOW_WIDTH // 2 - 74, overlay_y + 74)))

        if solved_count == len(LEVELS):
            sub_msg = "Vault unlocked! Click Secret (15/15) at top-right."
        elif is_last_level:
            sub_msg = "Open Secret Vault at top-right to check missing apples."
        else:
            sub_msg = "Loading next stage..."
        sub = fonts["hint"].render(sub_msg, True, (226, 232, 240))
        screen.blit(sub, sub.get_rect(center=(WINDOW_WIDTH // 2, overlay_y + 105)))


def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Zip Route — EE103")
    clock = pygame.time.Clock()

    fonts = {
        "title": pygame.font.SysFont(UI_FONT, 22, bold=True),
        "medium": pygame.font.SysFont(UI_FONT, 16, bold=True),
        "small": pygame.font.SysFont(MONO_FONT, 14, bold=True),
        "tiny": pygame.font.SysFont(MONO_FONT, 12, bold=True),
        "hint": pygame.font.SysFont(UI_FONT, 13),
        "big": pygame.font.SysFont(UI_FONT, 34, bold=True),
    }
    num_fonts = {}

    bg_animator = BackgroundAnimator(WINDOW_WIDTH, WINDOW_HEIGHT)
    worm_bg = WormBurrowBackground(WINDOW_WIDTH, WINDOW_HEIGHT)
    level_index = 0
    solved_levels = set()
    demo_backup = None
    win_particles = []

    mode = "puzzle"  # "puzzle" | "vault" | "finale"
    worm_path = [BONUS_START_CELL]
    bonus_solved = False

    def load_level(idx):
        bg_animator.set_theme(idx)
        lvl = LEVELS[idx]
        start = find_start_cell(lvl)
        return [start] if start else [], False, pygame.time.get_ticks(), 0

    def spawn_confetti(theme):
        for _ in range(70):
            win_particles.append(
                WinParticle(
                    WINDOW_WIDTH // 2 + random.uniform(-110, 110),
                    BOARD_Y + BOARD_SIZE // 2 + random.uniform(-50, 50),
                    random.choice([theme["path"], theme["core"], (255, 255, 255)]),
                )
            )

    path, solved, start_ticks, solved_at = load_level(level_index)
    dragging = False
    all_completed = False

    header_rect = pygame.Rect(BOARD_X - 12, 14, BOARD_SIZE + 24, 44)
    secret_btn = pygame.Rect(BOARD_X + BOARD_SIZE + 34, 17, 166, 38)
    prev_btn = pygame.Rect(BOARD_X - 12, 68, 100, 34)
    reset_btn = pygame.Rect(WINDOW_WIDTH // 2 - 64, 68, 128, 34)
    next_btn = pygame.Rect(BOARD_X + BOARD_SIZE + 12 - 100, 68, 100, 34)
    footer_rect = pygame.Rect(BOARD_X - 64, 602, BOARD_SIZE + 128, 74)

    vault_rect = pygame.Rect(WINDOW_WIDTH // 2 - 320, 92, 640, 516)
    vault_back_btn = pygame.Rect(vault_rect.x + 32, vault_rect.bottom - 62, 136, 40)
    vault_launch_btn = pygame.Rect(vault_rect.right - 252, vault_rect.bottom - 62, 220, 40)

    finale_back_btn = pygame.Rect(BOARD_X - 12, 68, 110, 34)
    finale_reset_btn = pygame.Rect(BOARD_X + BOARD_SIZE + 12 - 128, 68, 128, 34)
    finale_footer = pygame.Rect(BOARD_X - 76, 600, BOARD_SIZE + 152, 76)

    while True:
        now = pygame.time.get_ticks()
        level = LEVELS[level_index]
        theme = WORM_THEME if mode == "finale" else THEMES[level_index % len(THEMES)]
        mouse_pos = pygame.mouse.get_pos()
        pulse_val = (now / 180) % (2 * math.pi)
        is_last_level = level_index == len(LEVELS) - 1

        if mode == "puzzle" and solved and not all_completed and (now - solved_at) >= 1500:
            if not is_last_level:
                level_index += 1
                path, solved, start_ticks, solved_at = load_level(level_index)
                win_particles.clear()
            else:
                all_completed = True

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if mode == "puzzle":
                    if event.key == pygame.K_r:
                        all_completed = False
                        path, solved, start_ticks, solved_at = load_level(level_index)
                        win_particles.clear()
                    elif event.key == pygame.K_LEFT and level_index > 0:
                        all_completed = False
                        level_index -= 1
                        path, solved, start_ticks, solved_at = load_level(level_index)
                        win_particles.clear()
                    elif event.key == pygame.K_RIGHT and not is_last_level:
                        all_completed = False
                        level_index += 1
                        path, solved, start_ticks, solved_at = load_level(level_index)
                        win_particles.clear()
                    elif event.key == pygame.K_z and len(path) >= 2 and not solved:
                        path.pop()
                elif mode == "vault":
                    if event.key == pygame.K_ESCAPE:
                        mode = "puzzle"
                    elif event.key == pygame.K_u:
                        # Hidden shortcut: unlock all 15 apples for quick demo/testing
                        if demo_backup is None and len(solved_levels) < len(LEVELS):
                            demo_backup = set(solved_levels)
                        solved_levels.update(range(len(LEVELS)))
                    elif event.key == pygame.K_l:
                        # Hidden shortcut: lock/revert back to real progress (press again to reset to 0)
                        if demo_backup is not None:
                            solved_levels = set(demo_backup)
                            demo_backup = None
                        else:
                            solved_levels.clear()
                elif mode == "finale":
                    if event.key == pygame.K_ESCAPE:
                        mode = "puzzle"
                    elif event.key == pygame.K_r:
                        worm_path = [BONUS_START_CELL]
                        bonus_solved = False
                        win_particles.clear()
                    elif event.key == pygame.K_z and len(worm_path) >= 2 and not bonus_solved:
                        worm_path.pop()

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if mode == "puzzle":
                    if secret_btn.collidepoint(event.pos):
                        mode = "vault"
                        dragging = False
                    elif prev_btn.collidepoint(event.pos) and level_index > 0:
                        all_completed = False
                        level_index -= 1
                        path, solved, start_ticks, solved_at = load_level(level_index)
                        win_particles.clear()
                    elif next_btn.collidepoint(event.pos) and not is_last_level:
                        all_completed = False
                        level_index += 1
                        path, solved, start_ticks, solved_at = load_level(level_index)
                        win_particles.clear()
                    elif reset_btn.collidepoint(event.pos):
                        all_completed = False
                        path, solved, start_ticks, solved_at = load_level(level_index)
                        win_particles.clear()
                    elif not solved:
                        cell = pixel_to_cell(event.pos, level["grid_size"])
                        if cell is not None:
                            dragging = True
                            if cell != (path[-1] if path else None):
                                apply_move(path, cell, level)

                elif mode == "vault":
                    if vault_back_btn.collidepoint(event.pos):
                        mode = "puzzle"
                    elif vault_launch_btn.collidepoint(event.pos) and len(solved_levels) >= len(LEVELS):
                        mode = "finale"
                        worm_path = [BONUS_START_CELL]
                        bonus_solved = False
                        win_particles.clear()
                    else:
                        for idx, srect in enumerate(get_vault_slot_rects(vault_rect, len(LEVELS))):
                            if srect.collidepoint(event.pos):
                                level_index = idx
                                all_completed = False
                                path, solved, start_ticks, solved_at = load_level(level_index)
                                win_particles.clear()
                                mode = "puzzle"
                                break

                elif mode == "finale":
                    if finale_back_btn.collidepoint(event.pos):
                        mode = "puzzle"
                        dragging = False
                    elif finale_reset_btn.collidepoint(event.pos):
                        worm_path = [BONUS_START_CELL]
                        bonus_solved = False
                        win_particles.clear()
                    elif not bonus_solved:
                        cell = pixel_to_cell(event.pos, BONUS_GRID_SIZE)
                        if cell is not None:
                            dragging = True
                            if cell != worm_path[-1]:
                                apply_bonus_move(worm_path, cell)

            if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                dragging = False

            if event.type == pygame.MOUSEMOTION and dragging:
                if mode == "puzzle" and not solved:
                    cell = pixel_to_cell(event.pos, level["grid_size"])
                    if cell is not None and (not path or cell != path[-1]):
                        apply_move(path, cell, level)
                elif mode == "finale" and not bonus_solved:
                    cell = pixel_to_cell(event.pos, BONUS_GRID_SIZE)
                    if cell is not None and cell != worm_path[-1]:
                        apply_bonus_move(worm_path, cell)

        if mode == "puzzle" and not solved and is_solved(path, level):
            solved = True
            dragging = False
            solved_at = now
            solved_levels.add(level_index)
            spawn_confetti(theme)

        if mode == "finale" and not bonus_solved and is_bonus_solved(worm_path):
            bonus_solved = True
            dragging = False
            spawn_confetti(WORM_THEME)

        win_particles = [p for p in win_particles if p.life > 0]
        for p in win_particles:
            p.update()

        if mode == "finale":
            worm_bg.update_and_draw(screen)
        else:
            bg_animator.update_and_draw(screen)

        if mode == "puzzle":
            draw_translucent_rect(screen, header_rect, theme["hud_bg"], border_color=theme["panel_border"], radius=12)
            header_text = f"{level_index + 1:02d} / {len(LEVELS)}  ·  {level['name']}"
            title_surf = fonts["title"].render(header_text, True, theme["text_main"])
            screen.blit(title_surf, title_surf.get_rect(center=(header_rect.centerx - 12, header_rect.centery)))

            this_earned = level_index in solved_levels
            badge_pos = (header_rect.right - 26, header_rect.centery + 1)
            draw_apple_icon(screen, badge_pos, 10, APPLE_COLORS[level_index], locked=not this_earned, ring_hint=not this_earned)
            if this_earned:
                pygame.draw.circle(screen, (34, 197, 94), (badge_pos[0] + 10, badge_pos[1] - 9), 4)

            vault_ready = len(solved_levels) >= len(LEVELS)
            draw_button(
                screen,
                secret_btn,
                f"Secret {len(solved_levels)}/{len(LEVELS)}",
                fonts["small"],
                mouse_pos,
                theme,
                highlight=vault_ready,
                apple_color=APPLE_COLORS[level_index],
            )

            draw_button(screen, prev_btn, "< Prev", fonts["small"], mouse_pos, theme)
            draw_button(screen, reset_btn, "Restart (R)", fonts["small"], mouse_pos, theme)
            draw_button(screen, next_btn, "Next >", fonts["small"], mouse_pos, theme)

            draw_board(
                screen,
                level,
                level_index,
                path,
                solved,
                len(solved_levels),
                is_last_level,
                fonts,
                num_fonts,
                theme,
                pulse_val,
            )

            draw_translucent_rect(screen, footer_rect, theme["hud_bg"], border_color=theme["panel_border"], radius=12)
            elapsed_sec = ((solved_at if solved else now) - start_ticks) // 1000
            mins, secs = divmod(elapsed_sec, 60)
            total_cells = level["grid_size"] * level["grid_size"]
            stats_text = (
                f"{level['grid_size']}x{level['grid_size']} Board  ·  "
                f"{len(path)}/{total_cells} Filled  ·  "
                f"{mins:02d}:{secs:02d}  ·  "
                f"Apples: {len(solved_levels)}/{len(LEVELS)}"
            )
            stats_surf = fonts["small"].render(stats_text, True, theme["text_main"])
            screen.blit(stats_surf, stats_surf.get_rect(center=(WINDOW_WIDTH // 2, 625)))

            if len(solved_levels) == len(LEVELS):
                hint_text = "All 15 apples collected! Click Secret (15/15) at top-right to play the finale."
                hint_color = theme["accent"]
            else:
                hint_text = "Drag/click to route  ·  Backtrack or Z to undo  ·  R to restart  ·  <- / -> switch"
                hint_color = theme["text_muted"]
            hint_surf = fonts["hint"].render(hint_text, True, hint_color)
            screen.blit(hint_surf, hint_surf.get_rect(center=(WINDOW_WIDTH // 2, 653)))

        elif mode == "vault":
            draw_secret_vault(
                screen,
                solved_levels,
                len(LEVELS),
                fonts,
                mouse_pos,
                theme,
                vault_rect,
                vault_launch_btn,
                vault_back_btn,
            )

        elif mode == "finale":
            draw_translucent_rect(screen, header_rect, theme["hud_bg"], border_color=theme["panel_border"], radius=12)
            title_surf = fonts["title"].render("Orchard Burrow  ·  Secret Finale", True, theme["text_main"])
            screen.blit(title_surf, title_surf.get_rect(center=header_rect.center))

            draw_button(screen, finale_back_btn, "< Back", fonts["small"], mouse_pos, theme)
            draw_button(screen, finale_reset_btn, "Restart (R)", fonts["small"], mouse_pos, theme)

            draw_bonus_board(screen, worm_path, bonus_solved, BOARD_X, BOARD_Y, BOARD_SIZE, fonts, theme, pulse_val)
            draw_phrase_slots(screen, worm_path, bonus_solved, finale_footer, fonts, theme)

        for p in win_particles:
            p_surf = pygame.Surface((int(p.size * 2), int(p.size * 2)), pygame.SRCALPHA)
            alpha = int(255 * (p.life / p.max_life))
            pygame.draw.circle(p_surf, (*p.color, alpha), (int(p.size), int(p.size)), p.size)
            screen.blit(p_surf, (int(p.x - p.size), int(p.y - p.size)))

        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":
    main()