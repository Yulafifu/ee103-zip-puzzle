import math
import random
import pygame

from logic import is_adjacent

SECRET_PHRASE = "MASTER OF THE GRID"
SECRET_LETTERS = [ch for ch in SECRET_PHRASE if ch != " "]  # 15 letters exact

BONUS_GRID_SIZE = 4
BONUS_START_CELL = (0, 0)
BONUS_HOLE_CELL = (1, 2)

# 15 unique apple colors matching levels 1 -> 15
APPLE_COLORS = [
    (52, 211, 153),   # 1. Spring
    (20, 184, 166),   # 2. Lagoon
    (234, 179, 8),    # 3. Harvest
    (234, 88, 12),    # 4. Maple
    (225, 29, 72),    # 5. Desert
    (244, 114, 182),  # 6. Sakura
    (56, 189, 248),   # 7. Winter
    (96, 165, 250),   # 8. Rainy
    (6, 182, 212),    # 9. Ocean
    (16, 185, 129),   # 10. Circuit
    (163, 230, 53),   # 11. Firefly
    (250, 204, 21),   # 12. Storm
    (249, 115, 22),   # 13. Volcano
    (244, 63, 94),    # 14. Blood Moon
    (217, 70, 239),   # 15. Galaxy
]

LEVEL_SHORT_NAMES = [
    "Spring", "Lagoon", "Harvest", "Maple", "Desert",
    "Sakura", "Winter", "Rainy", "Ocean", "Circuit",
    "Firefly", "Storm", "Volcano", "Blood Moon", "Galaxy",
]

# Winding 15-step worm route (1 -> 15) ending adjacent to HOLE at (1, 2)
BONUS_APPLE_CELLS = [
    (0, 0), (0, 1), (1, 1), (1, 0),
    (2, 0), (3, 0), (3, 1), (2, 1),
    (2, 2), (3, 2), (3, 3), (2, 3),
    (1, 3), (0, 3), (0, 2),
]
APPLE_AT_CELL = {cell: idx for idx, cell in enumerate(BONUS_APPLE_CELLS)}

# Dedicated earthy underground theme for the Worm Finale
WORM_THEME = {
    "is_light": False,
    "panel_bg": (34, 22, 17),
    "panel_border": (217, 164, 65),
    "hud_bg": (28, 18, 14, 234),
    "cell_bg": (50, 33, 25),
    "cell_visited": (68, 46, 35),
    "cell_border": (94, 66, 48),
    "path": (132, 204, 22),
    "core": (254, 240, 138),
    "node_idle": (64, 44, 34),
    "node_idle_text": (254, 247, 232),
    "node_visited_text": (24, 15, 10),
    "ring": (250, 204, 21),
    "text_main": (254, 247, 232),
    "text_muted": (198, 168, 138),
    "accent": (250, 204, 21),
}


def _contrast_text_color(rgb):
    luminance = 0.299 * rgb[0] + 0.587 * rgb[1] + 0.114 * rgb[2]
    return (20, 13, 10) if luminance > 145 else (255, 252, 248)


def _draw_soft_glow(target, center, radius, rgb, max_alpha, steps=7):
    glow = pygame.Surface((radius * 2 + 2, radius * 2 + 2), pygame.SRCALPHA)
    for i in range(steps, 0, -1):
        frac = i / steps
        r = max(1, int(radius * frac))
        alpha = max(1, min(255, int(max_alpha * ((1.0 - frac) ** 1.3 + 0.16) / steps * 2.1)))
        pygame.draw.circle(glow, (*rgb, alpha), (radius + 1, radius + 1), r)
    target.blit(glow, (int(center[0] - radius - 1), int(center[1] - radius - 1)))


def _draw_soil_layer(target, w, h, top_y, amp, freq, phase, color):
    pts = [(0, h)]
    for x in range(0, w + 16, 16):
        y = top_y + math.sin(x * freq + phase) * amp + math.cos(x * freq * 1.8 + phase) * (amp * 0.45)
        pts.append((x, int(y)))
    pts.append((w, h))
    pygame.draw.polygon(target, color, pts)


def _draw_root_branch(target, start, segments, color, width):
    x, y = start
    for dx, dy in segments:
        nx, ny = x + dx, y + dy
        pygame.draw.line(target, color, (int(x), int(y)), (int(nx), int(ny)), max(1, width))
        x, y = nx, ny
        width = max(1, width - 1)


class WormBurrowBackground:
    """Dedicated underground orchard burrow cross-section scenery for the 4x4 finale."""

    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.time = 0.0
        self.backdrop = self._build_backdrop()
        self.spores = []
        for _ in range(42):
            self.spores.append({
                "x": random.uniform(0, width),
                "y": random.uniform(115, height),
                "r": random.uniform(1.5, 3.3),
                "vy": random.uniform(-0.28, -0.08),
                "phase": random.uniform(0, 6.28),
                "color": random.choice([(254, 240, 138), (190, 242, 100), (253, 186, 116)]),
                "alpha": random.randint(70, 155),
            })
        self.mushrooms = [
            (72, height - 118, 1.0, 0.3),
            (116, height - 108, 0.72, 1.8),
            (width - 84, height - 126, 1.05, 2.9),
            (width - 134, height - 114, 0.75, 4.2),
        ]
        self.peek_timer = 110
        self.peek_state = None

    def _build_backdrop(self):
        w, h = self.width, self.height
        rng = random.Random(10315)
        bg = pygame.Surface((w, h))

        sky_h = 104
        for y in range(sky_h):
            t = y / max(1, sky_h - 1)
            r = int(54 + (128 - 54) * t)
            g = int(42 + (78 - 42) * t)
            b = int(68 + (62 - 68) * t)
            pygame.draw.line(bg, (r, g, b), (0, y), (w, y))

        _draw_soft_glow(bg, (w - 130, 82), 95, (251, 191, 36), 115)

        for tx in (72, w - 76):
            pygame.draw.rect(bg, (78, 44, 28), (tx - 15, 0, 30, sky_h + 6))
            for ox, oy, cr in [(-34, 20, 38), (28, 16, 40), (0, 6, 42), (-52, 34, 26), (50, 30, 28)]:
                pygame.draw.circle(bg, (38, 102, 54), (tx + ox, oy), cr)
                pygame.draw.circle(bg, (54, 134, 66), (tx + ox - 4, oy - 4), int(cr * 0.65))
            for ax, ay, acol in [(-24, 28, (239, 68, 68)), (22, 24, (250, 204, 21)), (42, 38, (244, 114, 182))]:
                pygame.draw.circle(bg, acol, (tx + ax, ay), 5)

        pygame.draw.rect(bg, (44, 122, 58), (0, sky_h - 10, w, 20))
        for gx in range(0, w, 12):
            gh = rng.randint(6, 15)
            pygame.draw.polygon(bg, (64, 156, 72), [(gx, sky_h - 8), (gx + 5, sky_h - 8 - gh), (gx + 10, sky_h - 8)])

        _draw_soil_layer(bg, w, h, sky_h + 4, 8, 0.012, 0.4, (74, 46, 32))
        _draw_soil_layer(bg, w, h, 178, 14, 0.008, 1.7, (58, 36, 25))
        _draw_soil_layer(bg, w, h, 320, 18, 0.0065, 3.1, (44, 27, 19))
        _draw_soil_layer(bg, w, h, 490, 16, 0.0075, 4.6, (30, 18, 14))
        _draw_soil_layer(bg, w, h, 610, 12, 0.009, 0.9, (21, 13, 11))

        burrow_col = (20, 12, 9)
        burrow_rim = (92, 60, 42)
        for pts in [
            [(0, 260), (65, 285), (125, 250), (175, 305), (138, 375), (62, 392), (0, 360)],
            [(w, 290), (w - 75, 320), (w - 155, 285), (w - 190, 355), (w - 115, 405), (w, 385)],
        ]:
            pygame.draw.lines(bg, burrow_rim, False, pts, 30)
            pygame.draw.lines(bg, burrow_col, False, pts, 22)

        for cx, cy in [(94, h - 122), (w - 108, h - 128)]:
            pygame.draw.ellipse(bg, burrow_rim, (cx - 72, cy - 42, 144, 88))
            pygame.draw.ellipse(bg, (24, 15, 11), (cx - 66, cy - 36, 132, 76))
            _draw_soft_glow(bg, (cx, cy), 68, (250, 204, 21), 55)

        root_col = (94, 58, 38)
        root_hi = (118, 76, 48)
        for col, dx_off in ((root_col, 0), (root_hi, 1)):
            _draw_root_branch(bg, (72 + dx_off, sky_h + 4), [(-12, 34), (-22, 42), (10, 48), (-18, 52), (8, 44)], col, 8)
            _draw_root_branch(bg, (76 + dx_off, sky_h + 6), [(28, 30), (34, 44), (16, 40), (26, 36)], col, 7)
            _draw_root_branch(bg, (w - 76 + dx_off, sky_h + 4), [(14, 34), (20, 46), (-12, 44), (18, 48)], col, 8)
            _draw_root_branch(bg, (w - 80 + dx_off, sky_h + 6), [(-26, 28), (-38, 42), (-14, 48), (-28, 38)], col, 7)

        for _ in range(44):
            px = rng.choice([rng.randint(14, 232), rng.randint(w - 232, w - 14)])
            py = rng.randint(132, h - 22)
            pw = rng.randint(8, 22)
            ph = rng.randint(6, 14)
            stone_col = rng.choice([(66, 48, 38), (82, 60, 46), (52, 38, 31)])
            pygame.draw.ellipse(bg, stone_col, (px, py, pw, ph))
            pygame.draw.ellipse(bg, (108, 82, 64), (px + 2, py + 1, max(3, pw // 2), max(2, ph // 2)))

        for gx, gy, gcol in [(42, 468, (56, 189, 248)), (184, 512, (250, 204, 21)), (w - 54, 474, (244, 114, 182)), (w - 190, 520, (74, 222, 128))]:
            _draw_soft_glow(bg, (gx, gy), 18, gcol, 70, steps=4)
            pts = [(gx, gy - 8), (gx + 6, gy), (gx, gy + 8), (gx - 6, gy)]
            pygame.draw.polygon(bg, gcol, pts)

        return bg

    def update_and_draw(self, screen):
        self.time += 0.016
        w, h = self.width, self.height
        screen.blit(self.backdrop, (0, 0))
        fx = pygame.Surface((w, h), pygame.SRCALPHA)

        for mx, my, sc, ph in self.mushrooms:
            glow_a = int(38 + (math.sin(self.time * 1.8 + ph) * 0.5 + 0.5) * 38)
            pygame.draw.circle(fx, (254, 240, 138, glow_a), (mx, my - int(10 * sc)), int(28 * sc))
            pygame.draw.rect(fx, (245, 228, 198, 230), (mx - int(4 * sc), my - int(8 * sc), int(8 * sc), int(18 * sc)), border_radius=3)
            cap = pygame.Rect(mx - int(14 * sc), my - int(20 * sc), int(28 * sc), int(16 * sc))
            pygame.draw.ellipse(fx, (245, 158, 11, 235), cap)
            pygame.draw.circle(fx, (254, 249, 195, 210), (mx - int(5 * sc), my - int(14 * sc)), max(2, int(3 * sc)))
            pygame.draw.circle(fx, (254, 249, 195, 210), (mx + int(6 * sc), my - int(12 * sc)), max(1, int(2 * sc)))

        self.peek_timer -= 1
        if self.peek_timer <= 0 and self.peek_state is None:
            left_side = random.choice([True, False])
            self.peek_state = {
                "x": 140 if left_side else w - 156,
                "y": 370 if left_side else 398,
                "dir": 1 if left_side else -1,
                "t": 0.0,
            }
            self.peek_timer = random.randint(240, 380)
        if self.peek_state:
            pk = self.peek_state
            pk["t"] += 0.03
            if pk["t"] >= math.pi:
                self.peek_state = None
            else:
                extend = math.sin(pk["t"]) * 24.0
                for seg in range(4):
                    frac = max(0.0, extend - seg * 5.5)
                    if frac <= 0:
                        continue
                    sx = pk["x"] + pk["dir"] * frac
                    sy = pk["y"] - math.sin(pk["t"] * 4 + seg) * 2.5
                    pygame.draw.circle(fx, (244, 143, 177, 225), (int(sx), int(sy)), 6 if seg == 0 else 5)
                    if seg == 0:
                        pygame.draw.circle(fx, (25, 16, 16, 240), (int(sx + pk["dir"] * 2), int(sy - 2)), 1)

        for s in self.spores:
            s["y"] += s["vy"]
            s["x"] += math.sin(self.time * 1.1 + s["phase"]) * 0.28
            if s["y"] < 112:
                s["y"] = h + 8
                s["x"] = random.uniform(0, w)
            pygame.draw.circle(fx, (*s["color"], s["alpha"]), (int(s["x"]), int(s["y"])), int(s["r"]))

        screen.blit(fx, (0, 0))


def _can_step_bonus(worm_path, cell):
    if not worm_path:
        return cell == BONUS_START_CELL
    if cell in worm_path:
        return False
    if not is_adjacent(worm_path[-1], cell):
        return False
    if cell == BONUS_HOLE_CELL:
        return len(worm_path) == len(BONUS_APPLE_CELLS)
    # Eat apples strictly in level order 1 -> 2 -> ... -> 15
    return APPLE_AT_CELL.get(cell) == len(worm_path)


def get_next_target_cell(worm_path):
    """Return the exact next cell in the 1 -> 15 -> HOLE sequence."""
    if not worm_path:
        return BONUS_START_CELL
    if len(worm_path) < len(BONUS_APPLE_CELLS):
        return BONUS_APPLE_CELLS[len(worm_path)]
    if len(worm_path) == len(BONUS_APPLE_CELLS):
        return BONUS_HOLE_CELL
    return None


def apply_bonus_move(worm_path, cell):
    """Zip-style worm movement: follow apples 1 -> 15 in order, backtrack to undo, enter hole last."""
    if not worm_path:
        if cell == BONUS_START_CELL:
            worm_path.append(cell)
            return True
        return False

    if len(worm_path) >= 2 and cell == worm_path[-2]:
        worm_path.pop()
        return True

    if _can_step_bonus(worm_path, cell):
        worm_path.append(cell)
        return True
    return False


def is_bonus_solved(worm_path):
    return len(worm_path) == BONUS_GRID_SIZE * BONUS_GRID_SIZE and worm_path[-1] == BONUS_HOLE_CELL


def draw_apple_icon(surface, center, radius, color, locked=False, ring_hint=False):
    cx, cy = int(center[0]), int(center[1])
    r = max(5, int(radius))
    if locked and ring_hint:
        pygame.draw.circle(surface, color, (cx, cy + 1), r + 4, width=2)

    body_col = (76, 80, 96) if locked else color
    hi_col = (104, 108, 124) if locked else tuple(min(255, c + 65) for c in color)
    stem_col = (94, 96, 108) if locked else (120, 74, 42)
    leaf_col = (88, 96, 104) if locked else (74, 222, 128)

    offset = max(2, r // 4)
    pygame.draw.circle(surface, body_col, (cx - offset, cy + 1), int(r * 0.85))
    pygame.draw.circle(surface, body_col, (cx + offset, cy + 1), int(r * 0.85))
    pygame.draw.circle(surface, body_col, (cx, cy + max(2, r // 3)), int(r * 0.72))

    if not locked:
        pygame.draw.circle(surface, hi_col, (cx - offset - r // 5, cy - r // 5), max(2, r // 4))

    pygame.draw.line(surface, stem_col, (cx, cy - int(r * 0.6)), (cx + max(1, r // 6), cy - int(r * 1.15)), max(2, r // 6))
    leaf_pts = [
        (cx + max(1, r // 6), cy - int(r * 0.9)),
        (cx + int(r * 0.72), cy - int(r * 1.12)),
        (cx + int(r * 0.42), cy - int(r * 0.62)),
    ]
    pygame.draw.polygon(surface, leaf_col, leaf_pts)


def get_vault_slot_rects(panel_rect, total_levels=15):
    cols = 5
    slot_w, slot_h = 108, 94
    gap_x, gap_y = 12, 12
    grid_w = cols * slot_w + (cols - 1) * gap_x
    start_x = panel_rect.centerx - grid_w // 2
    start_y = panel_rect.y + 98
    rects = []
    for idx in range(total_levels):
        r, c = divmod(idx, cols)
        rects.append(pygame.Rect(start_x + c * (slot_w + gap_x), start_y + r * (slot_h + gap_y), slot_w, slot_h))
    return rects


def draw_secret_vault(
    screen, solved_levels, total_levels, fonts, mouse_pos, theme, panel_rect, launch_btn, back_btn
):
    shadow = pygame.Surface((panel_rect.width, panel_rect.height), pygame.SRCALPHA)
    pygame.draw.rect(shadow, (0, 0, 0, 150), shadow.get_rect(), border_radius=20)
    screen.blit(shadow, (panel_rect.x + 6, panel_rect.y + 8))

    pygame.draw.rect(screen, theme["panel_bg"], panel_rect, border_radius=18)
    pygame.draw.rect(screen, theme["panel_border"], panel_rect, width=2, border_radius=18)

    cx = panel_rect.centerx
    title = fonts["title"].render("Secret Apple Vault", True, theme["text_main"])
    screen.blit(title, title.get_rect(center=(cx, panel_rect.y + 34)))

    count = len(solved_levels)
    unlocked = count >= total_levels
    if unlocked:
        sub_txt = "All 15 apples collected! Click Play 4x4 Finale to uncover the secret phrase."
        sub_col = theme["accent"]
    else:
        sub_txt = f"Complete all {total_levels} levels ({count}/{total_levels}) · Click any card to jump to that level"
        sub_col = theme["text_muted"]
    sub = fonts["hint"].render(sub_txt, True, sub_col)
    screen.blit(sub, sub.get_rect(center=(cx, panel_rect.y + 68)))

    slot_rects = get_vault_slot_rects(panel_rect, total_levels)
    for idx, rect in enumerate(slot_rects):
        earned = idx in solved_levels
        hovered = rect.collidepoint(mouse_pos)
        fill = theme["cell_visited"] if (earned or hovered) else theme["cell_bg"]
        border = APPLE_COLORS[idx] if (earned or hovered) else theme["cell_border"]
        pygame.draw.rect(screen, fill, rect, border_radius=12)
        pygame.draw.rect(screen, border, rect, width=2 if (earned or hovered) else 1, border_radius=12)

        if earned:
            pygame.draw.circle(screen, (34, 197, 94), (rect.right - 12, rect.y + 12), 5)

        draw_apple_icon(
            screen,
            (rect.centerx, rect.y + 33),
            15,
            APPLE_COLORS[idx],
            locked=not earned,
            ring_hint=not earned,
        )

        lv_lbl = fonts["small"].render(f"Lv {idx + 1:02d}", True, theme["text_main"] if earned else theme["text_muted"])
        screen.blit(lv_lbl, lv_lbl.get_rect(center=(rect.centerx, rect.y + 63)))

        name_txt = LEVEL_SHORT_NAMES[idx] if idx < len(LEVEL_SHORT_NAMES) else f"Stage {idx + 1}"
        name_lbl = fonts["hint"].render(name_txt, True, APPLE_COLORS[idx] if earned else theme["text_muted"])
        screen.blit(name_lbl, name_lbl.get_rect(center=(rect.centerx, rect.y + 81)))

    buttons = [
        (back_btn, "Back", True, False),
        (launch_btn, "Play 4x4 Finale" if unlocked else f"Locked ({count}/{total_levels})", unlocked, True),
    ]

    for rect, text, enabled, primary in buttons:
        hover = enabled and rect.collidepoint(mouse_pos)
        if not enabled:
            fill = theme["cell_bg"]
            border = theme["cell_border"]
            tcol = theme["text_muted"]
        elif primary:
            fill = theme["accent"] if hover else theme["path"]
            border = theme["core"]
            tcol = theme["node_visited_text"]
        else:
            fill = theme["cell_visited"] if hover else theme["panel_bg"]
            border = theme["panel_border"]
            tcol = theme["text_main"]
        pygame.draw.rect(screen, fill, rect, border_radius=10)
        pygame.draw.rect(screen, border, rect, width=2 if hover else 1, border_radius=10)
        t_surf = fonts["small"].render(text, True, tcol)
        screen.blit(t_surf, t_surf.get_rect(center=rect.center))


def draw_bonus_board(screen, worm_path, solved, board_x, board_y, board_size, fonts, theme, pulse_val):
    cell_size = board_size / BONUS_GRID_SIZE
    pad = 6
    card_font = fonts.get("tiny", fonts["hint"])

    shadow = pygame.Surface((board_size + 24, board_size + 24), pygame.SRCALPHA)
    pygame.draw.rect(shadow, (0, 0, 0, 155), shadow.get_rect(), border_radius=20)
    screen.blit(shadow, (board_x - 8, board_y - 4))

    board_rect = pygame.Rect(board_x - 12, board_y - 12, board_size + 24, board_size + 24)
    pygame.draw.rect(screen, theme["panel_bg"], board_rect, border_radius=18)
    pygame.draw.rect(screen, theme["panel_border"], board_rect, width=2, border_radius=18)

    def center_of(cell):
        r, c = cell
        return (int(board_x + (c + 0.5) * cell_size), int(board_y + (r + 0.5) * cell_size))

    eaten_set = set(worm_path)
    hole_unlocked = len(worm_path) >= len(BONUS_APPLE_CELLS)
    next_cell = None if solved else get_next_target_cell(worm_path)
    glow_mix = 0.5 + 0.5 * math.sin(pulse_val)

    for r in range(BONUS_GRID_SIZE):
        for c in range(BONUS_GRID_SIZE):
            rect = pygame.Rect(
                int(board_x + c * cell_size + pad),
                int(board_y + r * cell_size + pad),
                int(cell_size - 2 * pad),
                int(cell_size - 2 * pad),
            )
            cell = (r, c)
            is_next = cell == next_cell
            fill = theme["cell_visited"] if cell in eaten_set else theme["cell_bg"]
            pygame.draw.rect(screen, fill, rect, border_radius=12)

            if is_next:
                hl = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
                pygame.draw.rect(hl, (254, 240, 138, int(16 + glow_mix * 20)), hl.get_rect(), border_radius=12)
                pygame.draw.rect(hl, (250, 204, 21, int(115 + glow_mix * 95)), hl.get_rect(), width=2, border_radius=12)
                screen.blit(hl, rect.topleft)
            else:
                pygame.draw.rect(screen, theme["cell_border"], rect, width=1, border_radius=12)

            cx, cy = rect.center
            if cell == BONUS_HOLE_CELL:
                hole_r = int(cell_size * 0.28)
                if hole_unlocked or solved:
                    ring_r = hole_r + 6 + int(math.sin(pulse_val) * 3)
                    pygame.draw.circle(screen, (250, 204, 21), (cx, cy), ring_r, width=3)
                pygame.draw.circle(screen, (14, 9, 7), (cx, cy), hole_r)
                pygame.draw.circle(screen, (250, 204, 21) if hole_unlocked else (112, 80, 58), (cx, cy), hole_r, width=3)
                tag = "ENTER" if hole_unlocked and not solved else ("HOME" if solved else "HOLE")
                tag_surf = fonts["hint"].render(tag, True, (254, 240, 138) if hole_unlocked else theme["text_muted"])
                screen.blit(tag_surf, tag_surf.get_rect(center=(cx, cy)))
            else:
                idx = APPLE_AT_CELL[cell]
                # Small, clean card-style corner number in the top-left of each tile
                num_col = (254, 240, 138) if is_next else (174, 146, 118)
                num_surf = card_font.render(str(idx + 1), True, num_col)
                screen.blit(num_surf, (rect.x + 8, rect.y + 6))

                if cell not in eaten_set:
                    a_rad = cell_size * (0.24 + glow_mix * 0.012 if is_next else 0.225)
                    draw_apple_icon(screen, (cx, cy + 4), a_rad, APPLE_COLORS[idx])

    # Colorful segmented worm body
    seg_width = int(cell_size * 0.36)
    if len(worm_path) >= 2:
        pts = [center_of(c) for c in worm_path]
        for i in range(len(pts) - 1):
            c_idx = APPLE_AT_CELL.get(worm_path[i], 14)
            col = APPLE_COLORS[c_idx]
            pygame.draw.line(screen, col, pts[i], pts[i + 1], seg_width)
            pygame.draw.circle(screen, col, pts[i], seg_width // 2)
        last_idx = APPLE_AT_CELL.get(worm_path[-1], 14)
        pygame.draw.circle(screen, APPLE_COLORS[last_idx], pts[-1], seg_width // 2)
    elif len(worm_path) == 1:
        p0 = center_of(worm_path[0])
        pygame.draw.circle(screen, APPLE_COLORS[APPLE_AT_CELL[worm_path[0]]], p0, seg_width // 2)

    dx, dy = (1, 0)
    if len(worm_path) >= 2:
        pr, pc = worm_path[-2]
        hr, hc = worm_path[-1]
        dx, dy = hc - pc, hr - pr

    # Letters reveal sequentially left-to-right (M, A, S, T, E, R...)
    for step_idx, cell in enumerate(worm_path):
        if step_idx >= len(SECRET_LETTERS):
            break
        col = APPLE_COLORS[APPLE_AT_CELL[cell]]
        txt_col = _contrast_text_color(col)
        cx, cy = center_of(cell)
        if not solved and step_idx == len(worm_path) - 1:
            cx -= dx * 5
            cy -= dy * 5
        ch_surf = fonts["medium"].render(SECRET_LETTERS[step_idx], True, txt_col)
        screen.blit(ch_surf, ch_surf.get_rect(center=(cx, cy)))

    # Worm head with eyes placed cleanly near the front rim
    if worm_path and not solved:
        hx, hy = center_of(worm_path[-1])
        head_r = seg_width // 2 + 4
        pygame.draw.circle(screen, (254, 249, 235), (hx, hy), head_r, width=2)
        px, py = -dy, dx
        for side in (-1, 1):
            ex = int(hx + dx * 12 + px * side * 7)
            ey = int(hy + dy * 12 + py * side * 7)
            pygame.draw.circle(screen, (255, 255, 255), (ex, ey), 4)
            pygame.draw.circle(screen, (20, 12, 10), (ex + dx, ey + dy), 2)

    if solved:
        overlay_y = board_y + (board_size - 124) // 2
        banner = pygame.Rect(board_x + 14, overlay_y, board_size - 28, 124)
        surf = pygame.Surface((banner.width, banner.height), pygame.SRCALPHA)
        pygame.draw.rect(surf, (24, 15, 11, 240), surf.get_rect(), border_radius=14)
        pygame.draw.rect(surf, (250, 204, 21), surf.get_rect(), width=2, border_radius=14)
        screen.blit(surf, banner.topleft)

        t1 = fonts["title"].render("SECRET UNLOCKED!", True, (254, 240, 138))
        t2 = fonts["medium"].render(SECRET_PHRASE, True, (254, 247, 232))
        t3 = fonts["hint"].render("Press R to replay finale  ·  Back to return", True, theme["text_muted"])
        screen.blit(t1, t1.get_rect(center=(board_x + board_size // 2, overlay_y + 32)))
        screen.blit(t2, t2.get_rect(center=(board_x + board_size // 2, overlay_y + 68)))
        screen.blit(t3, t3.get_rect(center=(board_x + board_size // 2, overlay_y + 102)))


def draw_phrase_slots(screen, worm_path, solved, rect, fonts, theme):
    surf = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
    pygame.draw.rect(surf, theme["hud_bg"], surf.get_rect(), border_radius=12)
    pygame.draw.rect(surf, theme["panel_border"], surf.get_rect(), width=1, border_radius=12)
    screen.blit(surf, rect.topleft)

    eaten_cnt = min(len(worm_path), len(SECRET_LETTERS))
    slot_w = 26
    gap = 6
    space_w = 18

    total_w = 0
    for ch in SECRET_PHRASE:
        total_w += space_w if ch == " " else (slot_w + gap)
    total_w -= gap

    x = rect.centerx - total_w // 2
    y = rect.y + 12
    letter_idx = 0

    for ch in SECRET_PHRASE:
        if ch == " ":
            x += space_w
            continue
        box = pygame.Rect(x, y, slot_w, 30)
        is_open = letter_idx < eaten_cnt
        col = APPLE_COLORS[letter_idx]
        pygame.draw.rect(screen, theme["cell_visited"] if is_open else theme["cell_bg"], box, border_radius=6)
        pygame.draw.rect(screen, col if is_open else theme["cell_border"], box, width=2 if is_open else 1, border_radius=6)
        txt = ch if is_open else "?"
        tcol = (255, 250, 240) if is_open else theme["text_muted"]
        t_surf = fonts["small"].render(txt, True, tcol)
        screen.blit(t_surf, t_surf.get_rect(center=box.center))
        x += slot_w + gap
        letter_idx += 1

    if solved:
        status = "Phrase complete! The worm made it home."
        st_col = theme["accent"]
    elif eaten_cnt == 15:
        status = "All 15 apples eaten! Guide the worm into the glowing burrow hole."
        st_col = theme["accent"]
    else:
        status = f"Apples: {eaten_cnt}/15  ·  Eat apples 1 -> 15 in order (Next: {eaten_cnt + 1}), then enter HOLE"
        st_col = theme["text_muted"]

    st_surf = fonts["hint"].render(status, True, st_col)
    screen.blit(st_surf, st_surf.get_rect(center=(rect.centerx, rect.bottom - 14)))