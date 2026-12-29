import math
import random
import pygame


THEMES = [
    # 1. Spring Morning (Crisp Sky Blue -> Fresh Spring Mint)
    {
        "is_light": True,
        "effect": "pollen",
        "bg_top": (136, 214, 248),
        "bg_bottom": (214, 248, 226),
        "panel_bg": (248, 253, 251),
        "panel_border": (52, 211, 153),
        "hud_bg": (248, 253, 251, 225),
        "cell_bg": (232, 247, 240),
        "cell_visited": (204, 243, 222),
        "cell_border": (176, 224, 202),
        "path": (16, 185, 129),
        "core": (167, 243, 208),
        "node_idle": (218, 236, 228),
        "node_idle_text": (18, 46, 36),
        "node_visited_text": (255, 255, 255),
        "ring": (5, 150, 105),
        "text_main": (15, 38, 28),
        "text_muted": (54, 96, 78),
        "accent": (16, 185, 129),
    },
    # 2. Turquoise Lagoon (Sunlit Coastal Sky -> Tropical Teal Water — bridges Spring -> Harvest)
    {
        "is_light": True,
        "effect": "bubbles",
        "bg_top": (146, 222, 236),
        "bg_bottom": (228, 244, 214),
        "panel_bg": (248, 253, 250),
        "panel_border": (20, 184, 166),
        "hud_bg": (248, 253, 250, 225),
        "cell_bg": (228, 246, 244),
        "cell_visited": (196, 238, 232),
        "cell_border": (166, 220, 216),
        "path": (13, 148, 136),
        "core": (153, 246, 228),
        "node_idle": (212, 234, 232),
        "node_idle_text": (15, 58, 56),
        "node_visited_text": (255, 255, 255),
        "ring": (15, 118, 110),
        "text_main": (12, 48, 46),
        "text_muted": (38, 94, 90),
        "accent": (13, 148, 136),
    },
    # 3. Harvest Valley (Coastal Sage-Cream -> Warm Wheat Gold + Windmill, Barn & Birds)
    {
        "is_light": True,
        "effect": "harvest",
        "bg_top": (186, 228, 206),
        "bg_bottom": (252, 216, 136),
        "panel_bg": (255, 252, 244),
        "panel_border": (202, 138, 4),
        "hud_bg": (255, 252, 244, 225),
        "cell_bg": (252, 245, 224),
        "cell_visited": (249, 230, 178),
        "cell_border": (232, 206, 148),
        "path": (180, 83, 9),
        "core": (254, 240, 138),
        "node_idle": (238, 226, 196),
        "node_idle_text": (66, 32, 6),
        "node_visited_text": (255, 255, 255),
        "ring": (217, 119, 6),
        "text_main": (66, 32, 6),
        "text_muted": (113, 63, 18),
        "accent": (202, 138, 4),
    },
    # 4. Maple Bridge (Warm Peach-Gold -> Autumn Amber Creek + Arched Bridge & Maples)
    {
        "is_light": True,
        "effect": "maple",
        "bg_top": (252, 204, 140),
        "bg_bottom": (232, 114, 54),
        "panel_bg": (255, 249, 242),
        "panel_border": (194, 65, 12),
        "hud_bg": (255, 248, 240, 225),
        "cell_bg": (252, 236, 219),
        "cell_visited": (250, 218, 185),
        "cell_border": (232, 192, 155),
        "path": (185, 28, 28),
        "core": (254, 202, 202),
        "node_idle": (237, 214, 192),
        "node_idle_text": (67, 20, 7),
        "node_visited_text": (255, 255, 255),
        "ring": (154, 52, 18),
        "text_main": (67, 20, 7),
        "text_muted": (124, 45, 18),
        "accent": (194, 65, 12),
    },
    # 5. Desert Sunset (Sunset Coral -> Terracotta Crimson + Grounded Tumbleweed)
    {
        "is_light": True,
        "effect": "sand",
        "bg_top": (242, 142, 110),
        "bg_bottom": (188, 72, 86),
        "panel_bg": (254, 246, 241),
        "panel_border": (190, 75, 65),
        "hud_bg": (254, 245, 240, 225),
        "cell_bg": (247, 230, 221),
        "cell_visited": (242, 208, 194),
        "cell_border": (222, 182, 168),
        "path": (159, 18, 57),
        "core": (253, 164, 175),
        "node_idle": (232, 205, 196),
        "node_idle_text": (76, 5, 25),
        "node_visited_text": (255, 255, 255),
        "ring": (190, 18, 60),
        "text_main": (76, 5, 25),
        "text_muted": (136, 19, 55),
        "accent": (190, 18, 60),
    },
    # 6. Sakura Dusk (Dusk Plum -> Sakura Rose + Lake, Torii & Floating Lanterns)
    {
        "is_light": True,
        "effect": "sakura",
        "bg_top": (118, 86, 152),
        "bg_bottom": (214, 136, 176),
        "panel_bg": (238, 226, 242),
        "panel_border": (162, 88, 152),
        "hud_bg": (238, 226, 242, 225),
        "cell_bg": (224, 208, 232),
        "cell_visited": (212, 184, 224),
        "cell_border": (194, 164, 208),
        "path": (186, 28, 96),
        "core": (251, 207, 232),
        "node_idle": (206, 186, 218),
        "node_idle_text": (64, 14, 52),
        "node_visited_text": (255, 255, 255),
        "ring": (147, 51, 234),
        "text_main": (54, 12, 82),
        "text_muted": (102, 42, 142),
        "accent": (186, 28, 96),
    },
    # 7. Winter Twilight (Twilight Violet-Indigo -> Icy Navy)
    {
        "is_light": False,
        "effect": "snow",
        "bg_top": (84, 72, 128),
        "bg_bottom": (30, 48, 80),
        "panel_bg": (32, 42, 68),
        "panel_border": (147, 197, 253),
        "hud_bg": (28, 37, 62, 225),
        "cell_bg": (45, 58, 90),
        "cell_visited": (58, 80, 118),
        "cell_border": (78, 98, 138),
        "path": (56, 189, 248),
        "core": (224, 242, 254),
        "node_idle": (62, 78, 116),
        "node_idle_text": (240, 249, 255),
        "node_visited_text": (15, 23, 42),
        "ring": (186, 230, 253),
        "text_main": (240, 249, 255),
        "text_muted": (168, 192, 226),
        "accent": (56, 189, 248),
    },
    # 8. Rainy Evening (Slate Navy -> Midnight Blue)
    {
        "is_light": False,
        "effect": "rain",
        "bg_top": (30, 44, 70),
        "bg_bottom": (12, 20, 38),
        "panel_bg": (18, 27, 44),
        "panel_border": (96, 165, 250),
        "hud_bg": (14, 22, 36, 225),
        "cell_bg": (29, 41, 63),
        "cell_visited": (41, 58, 87),
        "cell_border": (55, 74, 105),
        "path": (59, 130, 246),
        "core": (191, 219, 254),
        "node_idle": (46, 62, 88),
        "node_idle_text": (241, 245, 249),
        "node_visited_text": (255, 255, 255),
        "ring": (147, 197, 253),
        "text_main": (241, 245, 249),
        "text_muted": (148, 163, 184),
        "accent": (96, 165, 250),
    },
    # 9. Deep Ocean (Abyssal Blue-Cyan -> Deep Petrol + Jellyfish & Fish)
    {
        "is_light": False,
        "effect": "deep_bubbles",
        "bg_top": (12, 38, 60),
        "bg_bottom": (6, 22, 32),
        "panel_bg": (10, 25, 38),
        "panel_border": (34, 211, 238),
        "hud_bg": (8, 20, 32, 225),
        "cell_bg": (16, 38, 56),
        "cell_visited": (22, 54, 76),
        "cell_border": (34, 74, 98),
        "path": (6, 182, 212),
        "core": (165, 243, 252),
        "node_idle": (26, 54, 74),
        "node_idle_text": (236, 254, 255),
        "node_visited_text": (8, 38, 52),
        "ring": (103, 232, 249),
        "text_main": (236, 254, 255),
        "text_muted": (126, 182, 202),
        "accent": (34, 211, 238),
    },
    # 10. Cyber Circuit (Deep Teal-Emerald PCB — EE103 Theme)
    {
        "is_light": False,
        "effect": "circuit",
        "bg_top": (8, 36, 36),
        "bg_bottom": (5, 20, 18),
        "panel_bg": (9, 24, 24),
        "panel_border": (45, 212, 191),
        "hud_bg": (7, 19, 19, 230),
        "cell_bg": (15, 38, 36),
        "cell_visited": (22, 56, 50),
        "cell_border": (34, 78, 70),
        "path": (16, 185, 129),
        "core": (167, 243, 208),
        "node_idle": (24, 54, 50),
        "node_idle_text": (224, 252, 242),
        "node_visited_text": (6, 32, 26),
        "ring": (52, 211, 153),
        "text_main": (236, 253, 245),
        "text_muted": (118, 178, 162),
        "accent": (45, 212, 191),
    },
    # 11. Firefly Woods (Warm Moss-Pine -> Golden Fireflies — smoothly bridges PCB -> Storm)
    {
        "is_light": False,
        "effect": "fireflies",
        "bg_top": (15, 31, 20),
        "bg_bottom": (12, 17, 12),
        "panel_bg": (18, 25, 17),
        "panel_border": (190, 214, 54),
        "hud_bg": (15, 21, 14, 225),
        "cell_bg": (28, 38, 25),
        "cell_visited": (44, 56, 34),
        "cell_border": (62, 74, 48),
        "path": (168, 196, 26),
        "core": (250, 248, 196),
        "node_idle": (44, 54, 38),
        "node_idle_text": (252, 253, 226),
        "node_visited_text": (20, 24, 10),
        "ring": (250, 204, 21),
        "text_main": (252, 253, 226),
        "text_muted": (168, 184, 144),
        "accent": (190, 214, 54),
    },
    # 12. Obsidian Storm (Dark Olive-Bronze Charcoal + Forked Gold Lightning)
    {
        "is_light": False,
        "effect": "storm",
        "bg_top": (21, 23, 16),
        "bg_bottom": (14, 11, 11),
        "panel_bg": (20, 20, 15),
        "panel_border": (234, 179, 8),
        "hud_bg": (16, 16, 12, 235),
        "cell_bg": (32, 30, 23),
        "cell_visited": (50, 44, 29),
        "cell_border": (72, 62, 44),
        "path": (234, 179, 8),
        "core": (254, 249, 195),
        "node_idle": (48, 44, 34),
        "node_idle_text": (254, 249, 195),
        "node_visited_text": (22, 16, 6),
        "ring": (253, 224, 71),
        "text_main": (254, 249, 195),
        "text_muted": (186, 174, 144),
        "accent": (250, 204, 21),
    },
    # 13. Volcanic Abyss (Dark Charcoal-Crimson -> Pitch Obsidian & Blazing Orange Magma)
    {
        "is_light": False,
        "effect": "embers",
        "bg_top": (32, 13, 12),
        "bg_bottom": (14, 5, 8),
        "panel_bg": (24, 12, 13),
        "panel_border": (249, 115, 22),
        "hud_bg": (19, 9, 11, 235),
        "cell_bg": (38, 20, 21),
        "cell_visited": (58, 30, 28),
        "cell_border": (84, 42, 40),
        "path": (249, 115, 22),
        "core": (254, 215, 170),
        "node_idle": (60, 32, 32),
        "node_idle_text": (255, 247, 237),
        "node_visited_text": (26, 8, 6),
        "ring": (251, 146, 60),
        "text_main": (255, 247, 237),
        "text_muted": (198, 142, 132),
        "accent": (249, 115, 22),
    },
    # 14. Blood Moon (Deep Crimson-Plum Starry Night + Glowing Ruby Moon)
    {
        "is_light": False,
        "effect": "bloodmoon",
        "bg_top": (28, 9, 23),
        "bg_bottom": (15, 6, 20),
        "panel_bg": (23, 11, 22),
        "panel_border": (244, 63, 94),
        "hud_bg": (18, 8, 18, 235),
        "cell_bg": (38, 18, 34),
        "cell_visited": (60, 24, 44),
        "cell_border": (84, 38, 62),
        "path": (225, 29, 72),
        "core": (254, 205, 211),
        "node_idle": (58, 28, 48),
        "node_idle_text": (255, 241, 242),
        "node_visited_text": (255, 255, 255),
        "ring": (251, 113, 133),
        "text_main": (255, 241, 242),
        "text_muted": (196, 142, 168),
        "accent": (244, 63, 94),
    },
    # 15. Deep Galaxy (Final 7x7 Cosmic Rose-Magenta & Violet Nebula — seamlessly follows Blood Moon)
    {
        "is_light": False,
        "effect": "galaxy",
        "bg_top": (26, 9, 28),
        "bg_bottom": (12, 6, 22),
        "panel_bg": (21, 11, 27),
        "panel_border": (217, 70, 239),
        "hud_bg": (17, 9, 22, 235),
        "cell_bg": (35, 18, 44),
        "cell_visited": (56, 26, 68),
        "cell_border": (80, 40, 92),
        "path": (198, 48, 184),
        "core": (252, 214, 248),
        "node_idle": (54, 28, 66),
        "node_idle_text": (253, 244, 255),
        "node_visited_text": (255, 255, 255),
        "ring": (244, 114, 182),
        "text_main": (253, 244, 255),
        "text_muted": (196, 148, 204),
        "accent": (217, 70, 239),
    },
]


def _make_gradient(width, height, top_color, bottom_color):
    surf = pygame.Surface((width, height))
    for y in range(height):
        t = y / max(1, height - 1)
        r = int(top_color[0] + (bottom_color[0] - top_color[0]) * t)
        g = int(top_color[1] + (bottom_color[1] - top_color[1]) * t)
        b = int(top_color[2] + (bottom_color[2] - top_color[2]) * t)
        pygame.draw.line(surf, (r, g, b), (0, y), (width, y))
    return surf


def _draw_soft_glow(target, center, radius, rgb, max_alpha, steps=8):
    glow = pygame.Surface((radius * 2 + 2, radius * 2 + 2), pygame.SRCALPHA)
    for i in range(steps, 0, -1):
        frac = i / steps
        r = max(1, int(radius * frac))
        alpha = int(max_alpha * ((1.0 - frac) ** 1.4 + 0.15) / steps * 2.2)
        alpha = max(1, min(255, alpha))
        pygame.draw.circle(glow, (*rgb, alpha), (radius + 1, radius + 1), r)
    target.blit(glow, (int(center[0] - radius - 1), int(center[1] - radius - 1)))


def _draw_elliptical_glow(target, center, rx, ry, angle_deg, rgb, max_alpha, steps=7):
    box = int(max(rx, ry) * 2.4) + 6
    surf = pygame.Surface((box, box), pygame.SRCALPHA)
    cx = cy = box // 2
    for i in range(steps, 0, -1):
        frac = i / steps
        erx = max(2, int(rx * frac))
        ery = max(2, int(ry * frac))
        alpha = int(max_alpha * ((1.0 - frac) ** 1.3 + 0.18) / steps * 2.2)
        alpha = max(1, min(255, alpha))
        pygame.draw.ellipse(surf, (*rgb, alpha), (cx - erx, cy - ery, erx * 2, ery * 2))
    if angle_deg != 0:
        surf = pygame.transform.rotate(surf, angle_deg)
    target.blit(surf, surf.get_rect(center=(int(center[0]), int(center[1]))))


def _draw_hill_layer(target, w, h, base_y, amp1, amp2, freq1, phase, color):
    pts = [(0, h)]
    for x in range(0, w + 16, 16):
        y = base_y + math.sin(x * freq1 + phase) * amp1 + math.cos(x * freq1 * 1.9 + phase) * amp2
        pts.append((x, int(y)))
    pts.append((w, h))
    pygame.draw.polygon(target, color, pts)


def _draw_mountains(target, w, h, base_y, peak_h, step, color, rng, snow_color=None):
    ridge = [(0, base_y + rng.randint(-15, 20))]
    x = 0
    while x < w:
        x_peak = x + rng.randint(int(step * 0.4), int(step * 0.65))
        y_peak = base_y - rng.randint(int(peak_h * 0.55), peak_h)
        x_val = x + step
        y_val = base_y + rng.randint(-10, 24)
        ridge.append((x_peak, y_peak))
        ridge.append((x_val, y_val))
        x = x_val

    poly = [(0, h)] + ridge + [(w, h)]
    pygame.draw.polygon(target, color, poly)

    if snow_color:
        for i in range(1, len(ridge) - 1, 2):
            px, py = ridge[i]
            lx, ly = ridge[i - 1]
            rx, ry = ridge[i + 1]
            t = 0.28
            left_cap = (int(px + (lx - px) * t), int(py + (ly - py) * t))
            right_cap = (int(px + (rx - px) * t), int(py + (ry - py) * t))
            mid_cap = (px, int((left_cap[1] + right_cap[1]) / 2 + 8))
            pygame.draw.polygon(target, snow_color, [(px, py), left_cap, mid_cap, right_cap])


def _draw_pine(target, x, base_y, scale, color, snow_color=None):
    trunk_w = max(3, int(6 * scale))
    trunk_h = max(8, int(18 * scale))
    pygame.draw.rect(target, color, (int(x - trunk_w // 2), int(base_y - trunk_h), trunk_w, trunk_h))
    for tier in range(3):
        top_y = base_y - trunk_h - int((42 + tier * 20) * scale)
        bot_y = base_y - trunk_h - int((tier * 18) * scale)
        half_w = int((30 - tier * 7) * scale)
        pts = [(int(x), int(top_y)), (int(x - half_w), int(bot_y)), (int(x + half_w), int(bot_y))]
        pygame.draw.polygon(target, color, pts)
        if snow_color and tier == 2:
            cap = [
                (int(x), int(top_y)),
                (int(x - half_w * 0.55), int(top_y + (bot_y - top_y) * 0.45)),
                (int(x + half_w * 0.55), int(top_y + (bot_y - top_y) * 0.45)),
            ]
            pygame.draw.polygon(target, snow_color, cap)


def _draw_round_tree(target, x, base_y, scale, trunk_col, crown_col, accent_col):
    tw = max(4, int(9 * scale))
    th = max(24, int(55 * scale))
    pygame.draw.rect(target, trunk_col, (int(x - tw // 2), int(base_y - th), tw, th))
    cy = int(base_y - th)
    r = int(28 * scale)
    pygame.draw.circle(target, crown_col, (int(x), cy - int(8 * scale)), r)
    pygame.draw.circle(target, crown_col, (int(x - r * 0.65), cy + int(4 * scale)), int(r * 0.78))
    pygame.draw.circle(target, crown_col, (int(x + r * 0.65), cy + int(4 * scale)), int(r * 0.78))
    pygame.draw.circle(target, accent_col, (int(x - r * 0.25), cy - int(14 * scale)), int(r * 0.5))


def _draw_cloud(surf, x, y, scale, rgba):
    w = int(90 * scale)
    h = int(28 * scale)
    pygame.draw.ellipse(surf, rgba, (int(x), int(y), w, h))
    pygame.draw.ellipse(surf, rgba, (int(x + w * 0.18), int(y - h * 0.45), int(w * 0.55), int(h * 1.1)))
    pygame.draw.ellipse(surf, rgba, (int(x + w * 0.45), int(y - h * 0.22), int(w * 0.45), int(h * 0.95)))


def _draw_windmill_tower(target, cx, base_y, scale):
    tower_h = int(124 * scale)
    bot_w = int(28 * scale)
    top_w = int(15 * scale)
    body = [
        (cx - bot_w, base_y),
        (cx + bot_w, base_y),
        (cx + top_w, base_y - tower_h),
        (cx - top_w, base_y - tower_h),
    ]
    pygame.draw.polygon(target, (124, 72, 34), body)
    roof = [
        (cx - top_w - 5, base_y - tower_h + 2),
        (cx + top_w + 5, base_y - tower_h + 2),
        (cx, base_y - tower_h - int(22 * scale)),
    ]
    pygame.draw.polygon(target, (88, 46, 20), roof)
    pygame.draw.rect(target, (72, 38, 18), (cx - 6, base_y - 26, 12, 26), border_radius=4)
    pygame.draw.rect(target, (254, 240, 138), (cx - 4, base_y - int(72 * scale), 8, 12), border_radius=2)


def _draw_windmill_blades(surf, cx, cy, length, angle):
    arm_col = (88, 46, 20, 230)
    sail_col = (248, 232, 190, 215)
    for i in range(4):
        a = angle + i * (math.pi / 2)
        ex = cx + math.cos(a) * length
        ey = cy + math.sin(a) * length
        px = -math.sin(a) * 11
        py = math.cos(a) * 11
        sx = cx + math.cos(a) * (length * 0.24)
        sy = cy + math.sin(a) * (length * 0.24)
        sail = [
            (int(sx), int(sy)),
            (int(ex), int(ey)),
            (int(ex + px), int(ey + py)),
            (int(sx + px), int(sy + py)),
        ]
        pygame.draw.polygon(surf, sail_col, sail)
        pygame.draw.line(surf, arm_col, (int(cx), int(cy)), (int(ex), int(ey)), 3)
    pygame.draw.circle(surf, (66, 32, 12, 245), (int(cx), int(cy)), 6)


def _draw_barn_and_fence(target, cx, base_y, w):
    barn_w, barn_h = 84, 52
    x0 = cx - barn_w // 2
    y0 = base_y - barn_h
    pygame.draw.rect(target, (154, 62, 34), (x0, y0, barn_w, barn_h))
    roof = [
        (x0 - 8, y0 + 4),
        (x0 + 14, y0 - 22),
        (cx, y0 - 34),
        (x0 + barn_w - 14, y0 - 22),
        (x0 + barn_w + 8, y0 + 4),
    ]
    pygame.draw.polygon(target, (96, 42, 22), roof)
    door = pygame.Rect(cx - 14, base_y - 30, 28, 30)
    pygame.draw.rect(target, (112, 44, 24), door)
    pygame.draw.rect(target, (244, 224, 186), door, width=2)
    pygame.draw.line(target, (244, 224, 186), door.topleft, door.bottomright, 1)
    pygame.draw.line(target, (244, 224, 186), door.topright, door.bottomleft, 1)
    silo_x = cx + barn_w // 2 + 4
    pygame.draw.rect(target, (176, 134, 72), (silo_x, base_y - 84, 24, 84))
    pygame.draw.ellipse(target, (132, 88, 42), (silo_x - 1, base_y - 96, 26, 24))
    fence_y = base_y + 24
    pygame.draw.line(target, (118, 72, 34), (w - 228, fence_y - 16), (w, fence_y - 16), 3)
    pygame.draw.line(target, (118, 72, 34), (w - 228, fence_y - 7), (w, fence_y - 7), 3)
    for fx in range(w - 220, w, 28):
        pygame.draw.rect(target, (98, 58, 26), (fx, fence_y - 24, 5, 28))


def _draw_bird(surf, x, y, span, flap, rgba):
    wing_y = math.sin(flap) * (span * 0.45)
    pts = [
        (int(x - span), int(y - wing_y)),
        (int(x), int(y)),
        (int(x + span), int(y - wing_y)),
    ]
    pygame.draw.lines(surf, rgba, False, pts, 2)


def _draw_arched_bridge(target, x_start, x_end, base_y):
    wood_dark = (88, 34, 20)
    wood_mid = (128, 50, 26)
    span = x_end - x_start
    deck_pts = []
    rail_pts = []
    for i in range(15):
        t = i / 14
        x = x_start + t * span
        arch = math.sin(t * math.pi) * 38
        deck_pts.append((int(x), int(base_y - arch)))
        rail_pts.append((int(x), int(base_y - arch - 24)))
    for idx in (2, 7, 12):
        px, py = deck_pts[idx]
        pygame.draw.rect(target, wood_dark, (px - 4, py, 8, 62))
    for i in range(0, len(deck_pts), 2):
        pygame.draw.line(target, wood_dark, deck_pts[i], rail_pts[i], 3)
        pygame.draw.circle(target, (217, 119, 6), rail_pts[i], 4)
    pygame.draw.lines(target, wood_dark, False, deck_pts, 11)
    pygame.draw.lines(target, wood_mid, False, deck_pts, 6)
    pygame.draw.lines(target, wood_dark, False, rail_pts, 5)


def _draw_torii_gate(target, cx, base_y, scale, color):
    h_tot = int(112 * scale)
    span = int(68 * scale)
    pillar_w = max(5, int(9 * scale))
    pygame.draw.rect(target, color, (cx - span // 2, base_y - h_tot + int(14 * scale), pillar_w, h_tot - int(14 * scale)))
    pygame.draw.rect(target, color, (cx + span // 2 - pillar_w, base_y - h_tot + int(14 * scale), pillar_w, h_tot - int(14 * scale)))
    pygame.draw.rect(target, color, (cx - int(span * 0.66), base_y - h_tot + int(34 * scale), int(span * 1.32), max(5, int(8 * scale))))
    pygame.draw.rect(target, color, (cx - pillar_w // 2, base_y - h_tot + int(16 * scale), pillar_w, int(20 * scale)))
    top_y = base_y - h_tot + int(10 * scale)
    kasagi = [
        (cx - int(span * 0.82), top_y - int(6 * scale)),
        (cx - int(span * 0.55), top_y),
        (cx + int(span * 0.55), top_y),
        (cx + int(span * 0.82), top_y - int(6 * scale)),
        (cx + int(span * 0.74), top_y + int(11 * scale)),
        (cx - int(span * 0.74), top_y + int(11 * scale)),
    ]
    pygame.draw.polygon(target, color, kasagi)


def _draw_jellyfish(surf, cx, cy, scale, phase):
    pulse = math.sin(phase)
    rx = int((18 + pulse * 3.5) * scale)
    ry = int((13 - pulse * 2.0) * scale)
    pygame.draw.circle(surf, (94, 234, 212, 26), (int(cx), int(cy)), int(rx * 1.85))
    bell_rect = pygame.Rect(int(cx - rx), int(cy - ry), rx * 2, ry * 2)
    pygame.draw.ellipse(surf, (103, 232, 249, 105), bell_rect)
    pygame.draw.arc(surf, (207, 250, 254, 175), bell_rect, 0, math.pi, 2)
    pygame.draw.ellipse(surf, (165, 243, 252, 110), (int(cx - rx * 0.55), int(cy - ry * 0.55), int(rx * 1.1), int(ry * 0.9)))
    for t_idx in (-2, -1, 0, 1, 2):
        tx_base = cx + t_idx * (rx * 0.32)
        t_len = int((34 + (2 - abs(t_idx)) * 10) * scale)
        pts = []
        for s in range(0, t_len, 7):
            wave = math.sin(phase * 1.3 + s * 0.14 + t_idx) * (2.5 + s * 0.08)
            pts.append((int(tx_base + wave), int(cy + ry * 0.5 + s)))
        if len(pts) >= 2:
            pygame.draw.lines(surf, (153, 246, 228, 125), False, pts, 1)


def _draw_fish(surf, cx, cy, size, direction, wag, rgba):
    bw = int(size * 2.0)
    bh = int(size * 0.9)
    pygame.draw.ellipse(surf, rgba, (int(cx - bw // 2), int(cy - bh // 2), bw, bh))
    tail_x = cx - direction * (bw * 0.45)
    tail_end = cx - direction * (bw * 0.92)
    tail = [
        (int(tail_x), int(cy)),
        (int(tail_end), int(cy - bh * 0.55 + wag)),
        (int(tail_end), int(cy + bh * 0.55 + wag)),
    ]
    pygame.draw.polygon(surf, rgba, tail)


def _draw_blood_moon(target, cx, cy, radius):
    _draw_soft_glow(target, (cx, cy), int(radius * 2.9), (159, 18, 57), 95, steps=10)
    _draw_soft_glow(target, (cx, cy), int(radius * 1.75), (225, 29, 72), 145, steps=8)
    moon = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
    pygame.draw.circle(moon, (220, 48, 82, 255), (radius, radius), radius)
    pygame.draw.circle(moon, (251, 113, 133, 165), (radius - int(radius * 0.28), radius - int(radius * 0.25)), int(radius * 0.85))
    for ox, oy, cr in [(-0.22, -0.1, 0.28), (0.25, -0.22, 0.2), (0.18, 0.24, 0.32), (-0.15, 0.32, 0.18), (0.04, -0.02, 0.14)]:
        pygame.draw.circle(moon, (136, 19, 55, 115), (int(radius + ox * radius), int(radius + oy * radius)), int(cr * radius))
    pygame.draw.circle(moon, (76, 5, 25, 130), (radius + int(radius * 0.42), radius + int(radius * 0.36)), int(radius * 0.92))
    mask = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
    pygame.draw.circle(mask, (255, 255, 255, 255), (radius, radius), radius)
    moon.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
    target.blit(moon, (cx - radius, cy - radius))


def _draw_ringed_planet(target, cx, cy, radius):
    # Warm rose-amethyst ringed planet harmonizing with Blood Moon's crimson-plum tones
    ring_surf = pygame.Surface((radius * 6, radius * 4), pygame.SRCALPHA)
    rcx, rcy = radius * 3, radius * 2
    pygame.draw.arc(ring_surf, (244, 168, 224, 155), (rcx - int(radius * 2.3), rcy - int(radius * 0.62), int(radius * 4.6), int(radius * 1.24)), 0, math.pi, 5)
    pygame.draw.arc(ring_surf, (217, 119, 232, 115), (rcx - int(radius * 1.95), rcy - int(radius * 0.48), int(radius * 3.9), int(radius * 0.96)), 0, math.pi, 3)
    back_rot = pygame.transform.rotate(ring_surf, -22)
    target.blit(back_rot, back_rot.get_rect(center=(cx, cy)))

    _draw_soft_glow(target, (cx, cy), int(radius * 1.85), (192, 56, 168), 90)
    planet_surf = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
    pygame.draw.circle(planet_surf, (96, 36, 108, 255), (radius, radius), radius)
    pygame.draw.circle(planet_surf, (176, 72, 164, 180), (radius - int(radius * 0.25), radius - int(radius * 0.2)), int(radius * 0.88))
    pygame.draw.circle(planet_surf, (44, 14, 52, 175), (radius + int(radius * 0.35), radius + int(radius * 0.3)), int(radius * 0.88))
    mask = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
    pygame.draw.circle(mask, (255, 255, 255, 255), (radius, radius), radius)
    planet_surf.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
    target.blit(planet_surf, (cx - radius, cy - radius))

    front_surf = pygame.Surface((radius * 6, radius * 4), pygame.SRCALPHA)
    pygame.draw.arc(front_surf, (252, 204, 240, 205), (rcx - int(radius * 2.3), rcy - int(radius * 0.62), int(radius * 4.6), int(radius * 1.24)), math.pi, 2 * math.pi, 6)
    pygame.draw.arc(front_surf, (232, 121, 218, 145), (rcx - int(radius * 1.95), rcy - int(radius * 0.48), int(radius * 3.9), int(radius * 0.96)), math.pi, 2 * math.pi, 3)
    front_rot = pygame.transform.rotate(front_surf, -22)
    target.blit(front_rot, front_rot.get_rect(center=(cx, cy)))


def _draw_tumbleweed(surf, cx, cy, ground_y, radius, angle):
    col_dark = (96, 48, 22, 210)
    col_light = (154, 88, 44, 185)
    pygame.draw.ellipse(surf, (62, 22, 22, 85), (int(cx - radius * 0.85), int(ground_y - 3), int(radius * 1.7), 6))
    outer_pts = []
    for i in range(12):
        a = angle + i * (2 * math.pi / 12)
        r = radius * (0.84 if i % 2 == 0 else 1.05)
        outer_pts.append((int(cx + math.cos(a) * r), int(cy + math.sin(a) * r)))
    pygame.draw.polygon(surf, col_dark, outer_pts, width=2)
    for i in range(7):
        a1 = angle + i * 0.9
        a2 = angle + i * 0.9 + 2.35
        p1 = (int(cx + math.cos(a1) * radius * 0.9), int(cy + math.sin(a1) * radius * 0.9))
        p2 = (int(cx + math.cos(a2) * radius * 0.85), int(cy + math.sin(a2) * radius * 0.85))
        pygame.draw.line(surf, col_light if i % 2 == 0 else col_dark, p1, p2, 2)
    pygame.draw.circle(surf, col_dark, (int(cx), int(cy)), int(radius * 0.46), width=2)


def _generate_lightning(x_start, y_start, y_end):
    segments = []
    x, y = float(x_start), float(y_start)
    steps = 11
    dy = (y_end - y_start) / steps
    for i in range(steps):
        nx = x + random.uniform(-22, 22)
        ny = y + dy
        segments.append(((int(x), int(y)), (int(nx), int(ny)), 3 if i < 6 else 2))
        if i in (3, 6) and random.random() < 0.85:
            bx, by = nx, ny
            b_dir = random.choice([-1, 1])
            for _ in range(3):
                bnx = bx + b_dir * random.uniform(10, 24)
                bny = by + random.uniform(16, 30)
                segments.append(((int(bx), int(by)), (int(bnx), int(bny)), 1))
                bx, by = bnx, bny
        x, y = nx, ny
    return segments


class BackgroundAnimator:
    """Rich multi-layered procedural scenery + smooth 60 FPS animated atmosphere."""

    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.theme_index = -1
        self.backdrop = None
        self.particles = []
        self.clouds = []
        self.extras = []
        self.rare_event = None
        self.rare_timer = 0
        self.time = 0.0

    def set_theme(self, index):
        if index == self.theme_index:
            return
        self.theme_index = index
        theme = THEMES[index % len(THEMES)]
        self.backdrop = self._build_backdrop(index, theme)
        self.particles = []
        self.clouds = []
        self.extras = []
        self.rare_event = None
        self.rare_timer = random.randint(120, 220)
        self._seed_dynamic_layers(theme["effect"])

    def _build_backdrop(self, index, theme):
        w, h = self.width, self.height
        rng = random.Random(2027 + index * 37)
        bg = _make_gradient(w, h, theme["bg_top"], theme["bg_bottom"])
        effect = theme["effect"]

        if effect == "pollen":
            _draw_soft_glow(bg, (130, 115), 115, (255, 253, 224), 170)
            pygame.draw.circle(bg, (255, 252, 230), (130, 115), 34)
            _draw_hill_layer(bg, w, h, h - 220, 32, 14, 0.0045, 0.4, (134, 239, 172))
            _draw_hill_layer(bg, w, h, h - 155, 28, 12, 0.0055, 2.2, (74, 222, 128))
            _draw_hill_layer(bg, w, h, h - 90, 22, 10, 0.0065, 4.1, (34, 197, 94))
            for tx, sc in [(65, 1.15), (155, 0.85), (w - 75, 1.2), (w - 170, 0.8)]:
                _draw_round_tree(bg, tx, h - 85, sc, (120, 82, 54), (22, 163, 74), (74, 222, 128))
            for _ in range(36):
                fx = rng.choice([rng.randint(15, 230), rng.randint(w - 230, w - 15)])
                fy = rng.randint(h - 125, h - 18)
                col = rng.choice([(254, 240, 138), (255, 255, 255), (249, 168, 212)])
                pygame.draw.circle(bg, col, (fx, fy), rng.randint(2, 4))

        elif effect == "bubbles":
            horizon = int(h * 0.44)
            # Warm sunlit coastal sky above the lagoon bridging Spring Morning -> Harvest Valley
            sky = _make_gradient(w, horizon, theme["bg_top"], theme["bg_bottom"])
            bg.blit(sky, (0, 0))
            _draw_soft_glow(bg, (w - 145, 110), 118, (254, 246, 184), 175)
            pygame.draw.circle(bg, (255, 252, 232), (w - 145, 110), 32)
            # Distant tropical islands on horizon
            pygame.draw.polygon(bg, (74, 168, 152), [(0, horizon), (70, horizon - 50), (165, horizon - 26), (245, horizon)])
            pygame.draw.polygon(bg, (64, 154, 144), [(w - 250, horizon), (w - 150, horizon - 44), (w - 60, horizon - 58), (w, horizon - 18), (w, horizon)])
            # Tropical emerald-turquoise lagoon water
            ocean = _make_gradient(w, h - horizon, (38, 196, 178), (14, 114, 122))
            bg.blit(ocean, (0, horizon))
            shafts = pygame.Surface((w, h), pygame.SRCALPHA)
            for sx in (110, 210, w - 210, w - 110):
                pts = [(sx - 20, horizon), (sx + 20, horizon), (sx + 75, h), (sx - 45, h)]
                pygame.draw.polygon(shafts, (236, 254, 245, 24), pts)
            bg.blit(shafts, (0, 0))
            _draw_hill_layer(bg, w, h, h - 42, 14, 6, 0.006, 0.9, (14, 88, 92))
            _draw_hill_layer(bg, w, h, h - 22, 10, 4, 0.008, 2.7, (10, 68, 74))
            for rx, ry, rw, rh in [(32, h - 26, 46, 22), (170, h - 18, 38, 18), (w - 92, h - 24, 52, 24), (w - 205, h - 18, 34, 16)]:
                pygame.draw.ellipse(bg, (12, 60, 66), (rx, ry, rw, rh))

        elif effect == "harvest":
            sun = (w - 118, 116)
            rays = pygame.Surface((w, h), pygame.SRCALPHA)
            for angle_deg in range(118, 176, 11):
                rad1 = math.radians(angle_deg)
                rad2 = math.radians(angle_deg + 5)
                pts = [
                    sun,
                    (int(sun[0] + math.cos(rad1) * 950), int(sun[1] + math.sin(rad1) * 950)),
                    (int(sun[0] + math.cos(rad2) * 950), int(sun[1] + math.sin(rad2) * 950)),
                ]
                pygame.draw.polygon(rays, (255, 250, 220, 28), pts)
            bg.blit(rays, (0, 0))
            _draw_soft_glow(bg, sun, 130, (254, 240, 138), 190)
            pygame.draw.circle(bg, (255, 251, 232), sun, 38)

            plain_y = h - 188
            pygame.draw.rect(bg, (214, 178, 86), (0, plain_y, w, h - plain_y))
            pygame.draw.rect(bg, (194, 148, 56), (0, plain_y + 42, w, h - (plain_y + 42)))
            pygame.draw.rect(bg, (166, 118, 38), (0, plain_y + 104, w, h - (plain_y + 104)))
            furrow_surf = pygame.Surface((w, h), pygame.SRCALPHA)
            for fy in (plain_y + 20, plain_y + 66, plain_y + 128):
                pygame.draw.line(furrow_surf, (132, 86, 22, 42), (0, fy), (w, fy), 2)
            bg.blit(furrow_surf, (0, 0))

            _draw_windmill_tower(bg, 116, plain_y + 52, 1.08)
            _draw_barn_and_fence(bg, w - 124, plain_y + 44, w)
            for hx, hy, hr in [(44, plain_y + 66, 17), (186, plain_y + 58, 15)]:
                pygame.draw.circle(bg, (198, 148, 52), (hx, hy), hr)
                pygame.draw.circle(bg, (148, 98, 26), (hx, hy), hr, width=2)
                pygame.draw.circle(bg, (148, 98, 26), (hx, hy), int(hr * 0.55), width=2)

        elif effect == "maple":
            river_y = h - 195
            _draw_soft_glow(bg, (138, 152), 125, (254, 215, 170), 175)
            pygame.draw.circle(bg, (255, 237, 213), (138, 152), 34)
            pygame.draw.rect(bg, (194, 88, 42), (0, river_y - 26, w, 28))
            river = _make_gradient(w, h - river_y, (218, 122, 62), (138, 52, 34))
            bg.blit(river, (0, river_y))
            refl = pygame.Surface((w, h), pygame.SRCALPHA)
            for ry in range(river_y + 12, h - 12, 16):
                span = max(14, int(52 - (ry - river_y) * 0.16))
                pygame.draw.ellipse(refl, (255, 232, 195, 58), (138 - span, ry, span * 2, 4))
            bg.blit(refl, (0, 0))
            pygame.draw.polygon(bg, (112, 44, 24), [(0, river_y + 4), (72, river_y + 22), (0, river_y + 56)])
            _draw_arched_bridge(bg, 14, 238, river_y + 38)
            pygame.draw.polygon(bg, (112, 44, 24), [(w, river_y + 6), (w - 135, river_y + 26), (w, river_y + 68)])
            pygame.draw.rect(bg, (88, 34, 20), (w - 220, river_y + 36, 130, 10), border_radius=2)
            for dx in (w - 208, w - 160, w - 110):
                pygame.draw.rect(bg, (68, 24, 14), (dx, river_y + 44, 7, 44))
            lx, ly = w - 120, river_y + 36
            pygame.draw.rect(bg, (68, 24, 14), (lx, ly - 58, 5, 58))
            pygame.draw.line(bg, (68, 24, 14), (lx, ly - 54), (lx - 18, ly - 54), 4)
            _draw_soft_glow(bg, (lx - 16, ly - 42), 26, (254, 240, 138), 145, steps=6)
            pygame.draw.rect(bg, (254, 249, 195), (lx - 21, ly - 50, 10, 14), border_radius=3)
            trunk_col = (74, 30, 18)
            pygame.draw.rect(bg, trunk_col, (14, 0, 22, river_y + 44))
            pygame.draw.line(bg, trunk_col, (32, 155), (165, 115), 8)
            pygame.draw.rect(bg, trunk_col, (w - 38, 0, 24, river_y + 46))
            pygame.draw.line(bg, trunk_col, (w - 34, 140), (w - 172, 105), 8)
            canopy = pygame.Surface((w, h), pygame.SRCALPHA)
            for cx_c, cy_c in [(55, 88), (115, 76), (178, 105), (w - 58, 82), (w - 122, 72), (w - 182, 102)]:
                for _ in range(14):
                    ox = cx_c + rng.randint(-46, 46)
                    oy = cy_c + rng.randint(-38, 38)
                    col = rng.choice([(185, 28, 28, 215), (217, 70, 20, 210), (234, 118, 22, 205), (245, 158, 11, 195)])
                    pygame.draw.circle(canopy, col, (ox, oy), rng.randint(10, 22))
            bg.blit(canopy, (0, 0))

        elif effect == "sand":
            sun = (w - 155, int(h * 0.43))
            _draw_soft_glow(bg, sun, 150, (254, 202, 165), 190)
            pygame.draw.circle(bg, (255, 232, 205), sun, 52)
            _draw_hill_layer(bg, w, h, h - 225, 40, 10, 0.0036, 0.9, (205, 108, 92))
            _draw_hill_layer(bg, w, h, h - 150, 36, 14, 0.0044, 2.8, (168, 72, 68))
            _draw_hill_layer(bg, w, h, h - 80, 26, 10, 0.0052, 4.7, (118, 42, 48))
            for cx, cy, sc in [(95, h - 88, 1.0), (168, h - 122, 0.65), (w - 110, h - 92, 0.95)]:
                col = (88, 28, 36)
                ch = int(58 * sc)
                cw = max(6, int(10 * sc))
                pygame.draw.rect(bg, col, (cx - cw // 2, cy - ch, cw, ch), border_radius=4)
                pygame.draw.rect(bg, col, (cx - int(22 * sc), cy - int(36 * sc), int(20 * sc), max(5, int(8 * sc))), border_radius=3)
                pygame.draw.rect(bg, col, (cx - int(22 * sc), cy - int(50 * sc), max(5, int(8 * sc)), int(20 * sc)), border_radius=3)
                pygame.draw.rect(bg, col, (cx + cw // 2, cy - int(28 * sc), int(18 * sc), max(5, int(8 * sc))), border_radius=3)
                pygame.draw.rect(bg, col, (cx + int(16 * sc), cy - int(44 * sc), max(5, int(8 * sc)), int(22 * sc)), border_radius=3)

        elif effect == "sakura":
            lake_y = int(h * 0.66)
            for _ in range(32):
                pygame.draw.circle(bg, (250, 232, 255), (rng.randint(0, w), rng.randint(10, 180)), 1)
            _draw_soft_glow(bg, (132, 118), 96, (255, 240, 248), 145)
            pygame.draw.circle(bg, (255, 245, 252), (132, 118), 32)
            _draw_mountains(bg, w, h, lake_y - 18, 120, 145, (144, 92, 148), rng)
            _draw_hill_layer(bg, w, h, lake_y - 10, 18, 8, 0.005, 1.3, (108, 64, 120))
            lake = _make_gradient(w, h - lake_y, (124, 78, 132), (66, 40, 90))
            bg.blit(lake, (0, lake_y))
            refl = pygame.Surface((w, h), pygame.SRCALPHA)
            for ry in range(lake_y + 14, h - 10, 14):
                span = max(12, int(42 - (ry - lake_y) * 0.12))
                pygame.draw.ellipse(refl, (255, 228, 244, 52), (132 - span, ry, span * 2, 4))
            bg.blit(refl, (0, 0))
            pygame.draw.polygon(bg, (74, 38, 72), [(0, lake_y + 24), (175, lake_y + 12), (235, lake_y + 34), (0, lake_y + 42)])
            _draw_torii_gate(bg, 108, lake_y + 18, 1.08, (64, 22, 46))
            pygame.draw.polygon(bg, (74, 38, 72), [(w, lake_y + 20), (w - 190, lake_y + 14), (w - 235, lake_y + 34), (w, lake_y + 40)])
            _draw_round_tree(bg, w - 102, lake_y + 20, 0.92, (64, 28, 48), (196, 104, 148), (244, 174, 206))
            branch_col = (72, 28, 54)
            left_pts = [(0, 165), (75, 190), (150, 175), (218, 198)]
            right_pts = [(w, 135), (w - 80, 160), (w - 160, 148), (w - 222, 178)]
            pygame.draw.lines(bg, branch_col, False, left_pts, 6)
            pygame.draw.lines(bg, branch_col, False, right_pts, 6)
            blossom_surf = pygame.Surface((w, h), pygame.SRCALPHA)
            for pts in (left_pts, right_pts):
                for bx, by in pts[1:]:
                    for _ in range(13):
                        ox = bx + rng.randint(-34, 34)
                        oy = by + rng.randint(-28, 28)
                        col = rng.choice([(255, 228, 242, 215), (251, 207, 232, 205), (244, 143, 189, 190)])
                        pygame.draw.circle(blossom_surf, col, (ox, oy), rng.randint(6, 13))
            bg.blit(blossom_surf, (0, 0))

        elif effect == "snow":
            for _ in range(55):
                pygame.draw.circle(bg, (224, 242, 254), (rng.randint(0, w), rng.randint(0, h // 2)), rng.choice([1, 1, 2]))
            _draw_soft_glow(bg, (w - 135, 115), 95, (186, 230, 253), 130)
            pygame.draw.circle(bg, (240, 249, 255), (w - 135, 115), 28)
            _draw_mountains(bg, w, h, h - 190, 150, 135, (48, 58, 96), rng, snow_color=(196, 222, 244))
            _draw_mountains(bg, w, h, h - 115, 95, 115, (30, 44, 74), rng, snow_color=(158, 194, 224))
            _draw_hill_layer(bg, w, h, h - 55, 15, 6, 0.005, 0.5, (20, 34, 58))
            for px, sc in [(48, 1.15), (105, 0.85), (165, 1.0), (w - 52, 1.2), (w - 118, 0.9), (w - 178, 0.78)]:
                _draw_pine(bg, px, h - 42, sc, (14, 26, 48), snow_color=(192, 226, 248))

        elif effect == "rain":
            _draw_soft_glow(bg, (140, 130), 90, (148, 163, 184), 60)
            bx = 0
            while bx < w:
                bw = rng.randint(36, 70)
                bh = rng.randint(140, 290)
                pygame.draw.rect(bg, (21, 31, 48), (bx, h - bh, bw, bh))
                bx += bw - 4
            bx = 0
            while bx < w:
                bw = rng.randint(44, 82)
                bh = rng.randint(110, 250)
                rect = pygame.Rect(bx, h - bh, bw, bh)
                pygame.draw.rect(bg, (13, 20, 34), rect)
                pygame.draw.rect(bg, (30, 44, 68), rect, width=1)
                for wy in range(h - bh + 14, h - 22, 18):
                    for wx in range(bx + 10, bx + bw - 12, 14):
                        if rng.random() < 0.28:
                            wcol = rng.choice([(253, 224, 71), (251, 191, 36), (147, 197, 253)])
                            pygame.draw.rect(bg, wcol, (wx, wy, 6, 9))
                bx += bw + rng.randint(4, 14)

        elif effect == "deep_bubbles":
            shafts = pygame.Surface((w, h), pygame.SRCALPHA)
            for sx in (110, 220, w - 220, w - 100):
                pts = [(sx - 25, 0), (sx + 25, 0), (sx + 95, h), (sx - 55, h)]
                pygame.draw.polygon(shafts, (103, 232, 249, 18), pts)
            bg.blit(shafts, (0, 0))
            _draw_hill_layer(bg, w, h, h - 85, 24, 12, 0.005, 1.3, (7, 27, 42))
            _draw_hill_layer(bg, w, h, h - 42, 16, 8, 0.007, 3.6, (5, 18, 28))
            for cx, cy, ch in [(55, h - 38, 48), (115, h - 30, 34), (w - 68, h - 36, 52), (w - 135, h - 28, 36)]:
                pygame.draw.line(bg, (14, 78, 96), (cx, cy), (cx - 8, cy - ch), 5)
                pygame.draw.line(bg, (14, 78, 96), (cx, cy - ch // 2), (cx + 14, cy - ch + 8), 4)

        elif effect == "circuit":
            grid_surf = pygame.Surface((w, h), pygame.SRCALPHA)
            step = 40
            for x in range(0, w, step):
                pygame.draw.line(grid_surf, (45, 212, 191, 22), (x, 0), (x, h), 1)
            for y in range(0, h, step):
                pygame.draw.line(grid_surf, (45, 212, 191, 22), (0, y), (w, y), 1)
            for _ in range(30):
                sx = rng.randrange(0, w, step)
                sy = rng.randrange(0, h, step)
                ex = sx + rng.choice([-2, -1, 1, 2]) * step
                ey = sy + rng.choice([-2, -1, 1, 2]) * step
                pygame.draw.lines(grid_surf, (16, 185, 129, 55), False, [(sx, sy), (ex, sy), (ex, ey)], 2)
                pygame.draw.circle(grid_surf, (52, 211, 153, 95), (sx, sy), 4, width=2)
                pygame.draw.circle(grid_surf, (52, 211, 153, 95), (ex, ey), 4, width=2)
            bg.blit(grid_surf, (0, 0))
            for cx, cy, cw, ch in [(46, 155, 88, 120), (112, 445, 78, 78), (w - 144, 185, 92, 112), (w - 178, 435, 84, 84)]:
                chip = pygame.Rect(cx, cy, cw, ch)
                pygame.draw.rect(bg, (7, 22, 20), chip, border_radius=6)
                pygame.draw.rect(bg, (45, 212, 191), chip, width=1, border_radius=6)
                pygame.draw.circle(bg, (52, 211, 153), (cx + 12, cy + 12), 3)
                for py in range(cy + 14, cy + ch - 10, 14):
                    pygame.draw.line(bg, (94, 234, 212), (cx - 10, py), (cx, py), 2)
                    pygame.draw.line(bg, (94, 234, 212), (cx + cw, py), (cx + cw + 10, py), 2)

        elif effect == "fireflies":
            # Warm moss-gold starlight & moon bridging PCB -> Obsidian Storm
            for _ in range(45):
                pygame.draw.circle(bg, (254, 249, 195), (rng.randint(0, w), rng.randint(0, h // 2)), 1)
            _draw_soft_glow(bg, (130, 110), 92, (234, 230, 130), 95)
            pygame.draw.circle(bg, (254, 250, 205), (130, 110), 22)
            _draw_hill_layer(bg, w, h, h - 180, 28, 12, 0.0045, 0.8, (18, 28, 17))
            _draw_hill_layer(bg, w, h, h - 105, 22, 10, 0.006, 2.7, (12, 20, 12))
            for px in range(25, 235, 38):
                _draw_pine(bg, px, h - rng.randint(25, 75), rng.uniform(0.95, 1.45), (9, 16, 10))
            for px in range(w - 235, w - 15, 38):
                _draw_pine(bg, px, h - rng.randint(25, 75), rng.uniform(0.95, 1.45), (9, 16, 10))

        elif effect == "storm":
            _draw_soft_glow(bg, (135, 125), 185, (124, 104, 44), 55)
            _draw_soft_glow(bg, (w - 135, 120), 185, (146, 96, 36), 55)
            _draw_mountains(bg, w, h, h - 185, 175, 130, (22, 21, 17), rng)
            _draw_mountains(bg, w, h, h - 105, 115, 108, (13, 12, 11), rng)
            tx, ty = 92, h - 185
            pygame.draw.rect(bg, (10, 8, 8), (tx - 12, ty - 54, 24, 58))
            pygame.draw.polygon(bg, (10, 8, 8), [(tx - 16, ty - 54), (tx + 16, ty - 54), (tx, ty - 84)])
            _draw_soft_glow(bg, (tx, ty - 38), 22, (250, 204, 21), 135, steps=5)
            pygame.draw.rect(bg, (254, 249, 195), (tx - 2, ty - 42, 4, 8))

        elif effect == "embers":
            _draw_soft_glow(bg, (155, h - 35), 220, (234, 88, 12), 130)
            _draw_soft_glow(bg, (w - 155, h - 25), 230, (220, 38, 38), 125)
            _draw_mountains(bg, w, h, h - 185, 170, 138, (26, 10, 13), rng)
            _draw_mountains(bg, w, h, h - 102, 105, 114, (14, 5, 7), rng)
            lava = pygame.Surface((w, h), pygame.SRCALPHA)
            pygame.draw.lines(lava, (249, 115, 22, 135), False, [(35, h), (95, h - 48), (145, h - 22), (208, h - 64)], 3)
            pygame.draw.lines(lava, (254, 215, 170, 95), False, [(35, h), (95, h - 48), (145, h - 22), (208, h - 64)], 1)
            pygame.draw.lines(lava, (251, 146, 60, 135), False, [(w - 45, h), (w - 112, h - 58), (w - 178, h - 30)], 3)
            pygame.draw.lines(lava, (254, 215, 170, 95), False, [(w - 45, h), (w - 112, h - 58), (w - 178, h - 30)], 1)
            bg.blit(lava, (0, 0))

        elif effect == "bloodmoon":
            for _ in range(110):
                col = rng.choice([(255, 241, 242), (253, 164, 175), (244, 114, 182), (232, 121, 249)])
                pygame.draw.circle(bg, col, (rng.randint(0, w), rng.randint(0, int(h * 0.72))), rng.choice([1, 1, 2]))
            _draw_blood_moon(bg, w - 122, 188, 46)
            _draw_soft_glow(bg, (130, h - 165), 185, (159, 18, 57), 70)
            _draw_mountains(bg, w, h, h - 155, 130, 138, (28, 10, 24), rng)
            _draw_mountains(bg, w, h, h - 85, 80, 112, (16, 6, 16), rng)
            tx, ty = 84, h - 135
            pygame.draw.lines(bg, (10, 4, 10), False, [(tx, ty + 40), (tx - 6, ty), (tx - 24, ty - 42), (tx - 46, ty - 56)], 6)
            pygame.draw.lines(bg, (10, 4, 10), False, [(tx - 6, ty - 12), (tx + 18, ty - 48), (tx + 42, ty - 62)], 5)
            pygame.draw.lines(bg, (10, 4, 10), False, [(tx - 18, ty - 28), (tx + 4, ty - 66)], 3)

        elif effect == "galaxy":
            # Crimson-magenta & orchid-violet nebulae harmonizing seamlessly with Blood Moon
            _draw_soft_glow(bg, (132, 275), 195, (192, 38, 178), 88)
            _draw_soft_glow(bg, (w - 130, 420), 195, (157, 23, 120), 80)
            _draw_soft_glow(bg, (w - 145, 165), 165, (225, 29, 98), 75)
            _draw_soft_glow(bg, (150, h - 120), 165, (162, 28, 175), 65)
            for _ in range(160):
                sx, sy = rng.randint(0, w), rng.randint(0, h)
                col = rng.choice([(255, 255, 255), (251, 207, 232), (245, 176, 240), (253, 164, 175)])
                pygame.draw.circle(bg, col, (sx, sy), rng.choice([1, 1, 1, 2]))
            # Warm rose-fuchsia tilted spiral galaxy core in the left margin
            _draw_elliptical_glow(bg, (132, 275), 118, 48, 28, (217, 70, 212), 148, steps=9)
            _draw_elliptical_glow(bg, (132, 275), 56, 24, 28, (251, 207, 238), 198, steps=7)
            _draw_soft_glow(bg, (132, 275), 24, (255, 245, 252), 225, steps=6)
            # Warm rose-amethyst ringed planet in the right margin
            _draw_ringed_planet(bg, w - 125, 425, 42)

        return bg

    def _seed_dynamic_layers(self, effect):
        w, h = self.width, self.height

        if effect in ("pollen", "harvest", "bubbles", "maple"):
            for _ in range(5):
                self.clouds.append({
                    "x": random.uniform(-60, w),
                    "y": random.uniform(28, 175),
                    "scale": random.uniform(0.85, 1.5),
                    "vx": random.uniform(0.12, 0.28),
                })
        elif effect == "storm":
            for _ in range(8):
                self.clouds.append({
                    "x": random.uniform(-120, w),
                    "y": random.uniform(12, 165),
                    "scale": random.uniform(1.6, 2.7),
                    "vx": random.uniform(0.18, 0.42),
                })
        elif effect == "bloodmoon":
            for _ in range(6):
                self.clouds.append({
                    "x": random.uniform(-120, w),
                    "y": random.uniform(75, 290),
                    "scale": random.uniform(1.4, 2.3),
                    "vx": random.uniform(0.12, 0.28),
                })

        if effect == "pollen":
            for _ in range(40):
                self.particles.append({
                    "x": random.uniform(0, w),
                    "y": random.uniform(0, h),
                    "r": random.uniform(1.6, 3.4),
                    "vy": random.uniform(-0.32, -0.08),
                    "phase": random.uniform(0, 6.28),
                    "alpha": random.randint(75, 150),
                })
        elif effect == "harvest":
            for _ in range(30):
                self.particles.append({
                    "x": random.uniform(0, w),
                    "y": random.uniform(0, h),
                    "r": random.uniform(1.5, 3.0),
                    "vy": random.uniform(-0.28, -0.08),
                    "phase": random.uniform(0, 6.28),
                    "alpha": random.randint(70, 135),
                })
            for i in range(4):
                self.extras.append({
                    "kind": "bird",
                    "x": 90.0 + i * 38.0,
                    "y": 95.0 + (i % 2) * 22.0 + i * 6.0,
                    "vx": 0.42,
                    "span": random.uniform(7.5, 10.5),
                    "flap": random.uniform(0, 6.28),
                })
        elif effect == "bubbles":
            for _ in range(34):
                self.particles.append({
                    "x": random.uniform(0, w),
                    "y": random.uniform(h * 0.45, h),
                    "r": random.uniform(3, 10),
                    "vy": random.uniform(-0.65, -0.22),
                    "phase": random.uniform(0, 6.28),
                    "alpha": random.randint(50, 120),
                })
        elif effect == "maple":
            for _ in range(36):
                self.particles.append({
                    "x": random.uniform(0, w),
                    "y": random.uniform(0, h),
                    "rx": random.uniform(6, 10),
                    "ry": random.uniform(3, 5),
                    "vx": random.uniform(-0.1, 0.35),
                    "vy": random.uniform(0.35, 0.8),
                    "phase": random.uniform(0, 6.28),
                    "color": random.choice([(185, 28, 28), (217, 70, 20), (234, 118, 22)]),
                    "alpha": random.randint(120, 195),
                })
        elif effect == "deep_bubbles":
            for _ in range(28):
                self.particles.append({
                    "x": random.uniform(0, w),
                    "y": random.uniform(0, h),
                    "r": random.uniform(2.5, 8),
                    "vy": random.uniform(-0.55, -0.2),
                    "phase": random.uniform(0, 6.28),
                    "alpha": random.randint(45, 105),
                })
            self.extras.append({"kind": "jelly", "x": 105.0, "y": 260.0, "scale": 1.05, "phase": 0.4, "vy": -0.22})
            self.extras.append({"kind": "jelly", "x": w - 115.0, "y": 390.0, "scale": 1.15, "phase": 2.3, "vy": -0.20})
            self.extras.append({"kind": "jelly", "x": w - 185.0, "y": 185.0, "scale": 0.78, "phase": 4.1, "vy": -0.18})
            for i in range(6):
                self.extras.append({
                    "kind": "fish",
                    "x": 40.0 + i * 26.0 + random.uniform(-6, 6),
                    "y": 465.0 + random.uniform(-28, 28),
                    "vx": 0.65,
                    "size": random.uniform(6.5, 9.5),
                    "phase": random.uniform(0, 6.28),
                    "color": (56, 178, 172, 135),
                })
            for i in range(5):
                self.extras.append({
                    "kind": "fish",
                    "x": w - 60.0 - i * 24.0 + random.uniform(-6, 6),
                    "y": 255.0 + random.uniform(-24, 24),
                    "vx": -0.58,
                    "size": random.uniform(5.5, 8.5),
                    "phase": random.uniform(0, 6.28),
                    "color": (94, 214, 208, 120),
                })
        elif effect == "sakura":
            for _ in range(34):
                self.particles.append({
                    "x": random.uniform(0, w),
                    "y": random.uniform(0, h),
                    "rx": random.uniform(6, 10),
                    "ry": random.uniform(3, 5),
                    "vx": random.uniform(0.25, 0.6),
                    "vy": random.uniform(0.35, 0.8),
                    "phase": random.uniform(0, 6.28),
                    "alpha": random.randint(110, 185),
                })
        elif effect == "sand":
            for _ in range(55):
                self.particles.append({
                    "x": random.uniform(0, w),
                    "y": random.uniform(0, h),
                    "vx": random.uniform(0.7, 1.6),
                    "len": random.uniform(10, 28),
                    "alpha": random.randint(40, 95),
                })
            self.rare_timer = 75
        elif effect == "snow":
            for _ in range(75):
                layer = random.choice([1, 2, 3])
                self.particles.append({
                    "x": random.uniform(0, w),
                    "y": random.uniform(0, h),
                    "r": layer * 1.15,
                    "vy": 0.24 * layer,
                    "phase": random.uniform(0, 6.28),
                    "alpha": 65 + layer * 48,
                })
        elif effect == "rain":
            for _ in range(65):
                self.particles.append({
                    "x": random.uniform(0, w),
                    "y": random.uniform(0, h),
                    "vy": random.uniform(3.4, 5.4),
                    "len": random.uniform(11, 20),
                    "alpha": random.randint(45, 100),
                })
        elif effect == "circuit":
            step = 40
            for _ in range(24):
                horiz = random.choice([True, False])
                self.particles.append({
                    "x": random.randrange(0, w, step),
                    "y": random.randrange(0, h, step),
                    "dx": random.choice([-1, 1]) if horiz else 0,
                    "dy": 0 if horiz else random.choice([-1, 1]),
                    "speed": random.uniform(0.8, 1.5),
                    "step": step,
                    "dist": 0.0,
                })
        elif effect == "fireflies":
            for _ in range(38):
                self.particles.append({
                    "x": random.uniform(0, w),
                    "y": random.uniform(0, h),
                    "vx": random.uniform(-0.26, 0.26),
                    "vy": random.uniform(-0.26, 0.26),
                    "r": random.uniform(2.0, 4.2),
                    "phase": random.uniform(0, 6.28),
                    "speed": random.uniform(0.02, 0.05),
                })
        elif effect == "storm":
            for _ in range(72):
                self.particles.append({
                    "x": random.uniform(0, w),
                    "y": random.uniform(0, h),
                    "vy": random.uniform(4.8, 7.2),
                    "len": random.uniform(14, 24),
                    "alpha": random.randint(32, 72),
                })
            self.rare_timer = 90
        elif effect == "embers":
            for _ in range(56):
                self.particles.append({
                    "x": random.uniform(0, w),
                    "y": random.uniform(0, h),
                    "r": random.uniform(1.5, 3.6),
                    "vy": random.uniform(-0.78, -0.26),
                    "phase": random.uniform(0, 6.28),
                    "alpha": random.randint(95, 200),
                })
        elif effect == "bloodmoon":
            for _ in range(44):
                self.particles.append({
                    "x": random.uniform(0, w),
                    "y": random.uniform(0, h),
                    "r": random.uniform(1.4, 3.2),
                    "vy": random.uniform(-0.42, -0.14),
                    "phase": random.uniform(0, 6.28),
                    "color": random.choice([(251, 113, 133), (254, 205, 211), (244, 63, 94)]),
                    "alpha": random.randint(75, 165),
                })
        elif effect == "galaxy":
            for i in range(95):
                arm = i % 2
                dist = random.uniform(12, 128)
                angle = arm * math.pi + dist * 0.042 + random.uniform(-0.34, 0.34)
                self.particles.append({
                    "dist": dist,
                    "angle": angle,
                    "speed": 0.002 + (0.004 / (1 + dist * 0.03)),
                    "r": random.uniform(1.1, 2.5),
                    "color": random.choice([(255, 245, 252), (251, 207, 232), (244, 114, 182), (232, 121, 249)]),
                    "alpha": random.randint(105, 220),
                })

    def update_and_draw(self, screen):
        self.time += 0.016
        theme = THEMES[self.theme_index % len(THEMES)]
        effect = theme["effect"]
        w, h = self.width, self.height

        screen.blit(self.backdrop, (0, 0))
        fx = pygame.Surface((w, h), pygame.SRCALPHA)

        if self.clouds:
            if effect == "storm":
                cloud_rgba = (36, 30, 26, 150)
            elif effect == "bloodmoon":
                cloud_rgba = (56, 16, 36, 90)
            elif effect == "maple":
                cloud_rgba = (255, 238, 218, 75)
            else:
                cloud_rgba = (255, 255, 255, 95)
            for c in self.clouds:
                c["x"] += c["vx"]
                if c["x"] > w + 180:
                    c["x"] = -220
                _draw_cloud(fx, c["x"], c["y"], c["scale"], cloud_rgba)

        if effect == "pollen":
            for p in self.particles:
                p["y"] += p["vy"]
                p["x"] += math.sin(self.time + p["phase"]) * 0.25
                if p["y"] < -10:
                    p["y"] = h + 10
                    p["x"] = random.uniform(0, w)
                pygame.draw.circle(fx, (255, 255, 255, p["alpha"]), (int(p["x"]), int(p["y"])), int(p["r"]))

        elif effect == "bubbles":
            horizon = int(h * 0.44)
            for wy in range(horizon + 22, h - 80, 42):
                pts = []
                for wx in range(0, w + 32, 32):
                    y_off = math.sin(wx * 0.015 + self.time * 0.9 + wy * 0.04) * 4
                    pts.append((wx, int(wy + y_off)))
                pygame.draw.lines(fx, (255, 255, 255, 34), False, pts, 2)

            seaweeds = [
                (28, 225, (16, 138, 102, 185), 6),
                (58, 185, (22, 163, 114, 175), 5),
                (92, 245, (15, 118, 92, 195), 7),
                (136, 165, (34, 178, 124, 170), 5),
                (182, 205, (16, 138, 102, 180), 6),
                (224, 145, (22, 163, 114, 165), 5),
                (w - 34, 235, (15, 118, 92, 195), 7),
                (w - 70, 180, (34, 178, 124, 175), 5),
                (w - 114, 248, (16, 138, 102, 185), 6),
                (w - 160, 170, (22, 163, 114, 170), 5),
                (w - 208, 195, (15, 118, 92, 180), 6),
            ]
            for sx, sh, scol, sw in seaweeds:
                pts = []
                for step_i in range(0, sh, 14):
                    sway = math.sin(self.time * 1.15 + step_i * 0.032 + sx * 0.05) * (step_i * 0.095)
                    pts.append((int(sx + sway), h - step_i))
                if len(pts) >= 2:
                    pygame.draw.lines(fx, scol, False, pts, sw)

            for p in self.particles:
                p["y"] += p["vy"]
                p["x"] += math.sin(self.time * 1.1 + p["phase"]) * 0.3
                if p["y"] < horizon:
                    p["y"] = h + 15
                    p["x"] = random.uniform(0, w)
                pygame.draw.circle(fx, (255, 255, 255, p["alpha"]), (int(p["x"]), int(p["y"])), int(p["r"]), width=1)

        elif effect == "harvest":
            for item in self.extras:
                if item["kind"] == "bird":
                    item["x"] += item["vx"]
                    item["flap"] += 0.08
                    if item["x"] > w + 40:
                        item["x"] = -40
                    _draw_bird(fx, item["x"], item["y"] + math.sin(item["flap"] * 0.5) * 4, item["span"], item["flap"], (98, 62, 28, 145))
            plain_y = h - 188
            _draw_windmill_blades(fx, 116, plain_y + 52 - 110, 64, self.time * 0.52)
            stalks = [
                (20, 125), (42, 148), (66, 118), (90, 138), (118, 112), (146, 132), (176, 108), (204, 122),
                (w - 22, 134), (w - 46, 150), (w - 72, 124), (w - 102, 140), (w - 132, 114), (w - 164, 130), (w - 196, 108),
            ]
            for sx, sh in stalks:
                tip_sway = math.sin(self.time * 1.35 + sx * 0.04) * 12
                mid_x = sx + tip_sway * 0.45
                tip_x = sx + tip_sway
                tip_y = h - sh
                pygame.draw.lines(fx, (152, 104, 24, 215), False, [(sx, h), (int(mid_x), int(h - sh * 0.55)), (int(tip_x), int(tip_y))], 2)
                pygame.draw.ellipse(fx, (234, 179, 48, 235), (int(tip_x - 4), int(tip_y - 10), 8, 18))
            for p in self.particles:
                p["y"] += p["vy"]
                p["x"] += math.sin(self.time * 0.8 + p["phase"]) * 0.3
                if p["y"] < -10:
                    p["y"] = h + 10
                    p["x"] = random.uniform(0, w)
                pygame.draw.circle(fx, (254, 249, 195, p["alpha"]), (int(p["x"]), int(p["y"])), int(p["r"]))

        elif effect == "maple":
            river_y = h - 195
            for wy in range(river_y + 24, h - 16, 36):
                pts = []
                for wx in range(0, w + 32, 32):
                    y_off = math.sin(wx * 0.014 + self.time * 0.8 + wy * 0.05) * 3
                    pts.append((wx, int(wy + y_off)))
                pygame.draw.lines(fx, (254, 224, 180, 36), False, pts, 2)
            for p in self.particles:
                p["y"] += p["vy"]
                p["x"] += p["vx"] + math.sin(self.time * 1.4 + p["phase"]) * 0.48
                if p["y"] > h + 15 or p["x"] > w + 15:
                    p["y"] = -12
                    p["x"] = random.uniform(-40, w)
                rect = pygame.Rect(int(p["x"]), int(p["y"]), int(p["rx"]), int(p["ry"]))
                pygame.draw.ellipse(fx, (*p["color"], p["alpha"]), rect)

        elif effect == "sand":
            for p in self.particles:
                p["x"] += p["vx"]
                if p["x"] > w + 30:
                    p["x"] = -30
                    p["y"] = random.uniform(0, h)
                pygame.draw.line(
                    fx,
                    (255, 240, 225, p["alpha"]),
                    (int(p["x"]), int(p["y"])),
                    (int(p["x"] + p["len"]), int(p["y"] + 2)),
                    1,
                )
            self.rare_timer -= 1
            if self.rare_timer <= 0 and self.rare_event is None:
                self.rare_event = {
                    "x": -32.0,
                    "vx": random.uniform(1.8, 2.4),
                    "rot": 0.0,
                    "r": random.uniform(17, 22),
                    "dust": [],
                }
                self.rare_timer = random.randint(200, 320)
            if self.rare_event:
                tw = self.rare_event
                tw["x"] += tw["vx"]
                tw["rot"] += tw["vx"] / tw["r"]
                dune_y = h - 76 + math.sin(tw["x"] * 0.0052 + 4.7) * 24 + math.cos(tw["x"] * 0.0052 * 1.9 + 4.7) * 8
                jostle = abs(math.sin(tw["rot"] * 1.5)) * 2.5
                if random.random() < 0.28:
                    tw["dust"].append({"x": tw["x"] - tw["r"] * 0.5, "y": dune_y - 2, "r": random.uniform(2, 4), "life": 22})
                tw["dust"] = [d for d in tw["dust"] if d["life"] > 0]
                for d in tw["dust"]:
                    d["x"] -= 0.45
                    d["y"] -= 0.25
                    d["life"] -= 1
                    da = int(85 * (d["life"] / 22))
                    pygame.draw.circle(fx, (245, 200, 175, da), (int(d["x"]), int(d["y"])), int(d["r"]))
                _draw_tumbleweed(fx, tw["x"], dune_y - tw["r"] + 2 - jostle, dune_y, tw["r"], tw["rot"])
                if tw["x"] > w + 45:
                    self.rare_event = None

        elif effect == "sakura":
            lanterns = [(66, int(h * 0.77), 0.2), (178, int(h * 0.84), 1.7), (w - 82, int(h * 0.78), 3.1), (w - 185, int(h * 0.86), 4.4)]
            for lx, ly, ph in lanterns:
                bob = math.sin(self.time * 1.3 + ph) * 3
                glow_a = int(55 + (math.sin(self.time * 2.0 + ph) * 0.5 + 0.5) * 35)
                pygame.draw.circle(fx, (254, 215, 170, glow_a), (lx, int(ly + bob)), 24)
                pygame.draw.rect(fx, (254, 240, 138, 220), (lx - 7, int(ly + bob - 9), 14, 18), border_radius=5)
                pygame.draw.rect(fx, (124, 45, 18, 200), (lx - 7, int(ly + bob - 9), 14, 3))
                pygame.draw.rect(fx, (124, 45, 18, 200), (lx - 7, int(ly + bob + 6), 14, 3))
                pygame.draw.ellipse(fx, (254, 215, 170, 55), (lx - 11, int(ly + bob + 14), 22, 5))

            for p in self.particles:
                p["y"] += p["vy"]
                p["x"] += p["vx"] + math.sin(self.time * 1.4 + p["phase"]) * 0.45
                if p["y"] > h + 15 or p["x"] > w + 15:
                    p["y"] = -12
                    p["x"] = random.uniform(-40, w)
                rect = pygame.Rect(int(p["x"]), int(p["y"]), int(p["rx"]), int(p["ry"]))
                pygame.draw.ellipse(fx, (255, 228, 242, p["alpha"]), rect)

        elif effect == "snow":
            for p in self.particles:
                p["y"] += p["vy"]
                p["x"] += math.sin(self.time * 0.9 + p["phase"]) * 0.32
                if p["y"] > h + 10:
                    p["y"] = -10
                    p["x"] = random.uniform(0, w)
                pygame.draw.circle(fx, (240, 249, 255, p["alpha"]), (int(p["x"]), int(p["y"])), int(p["r"]))

        elif effect == "rain":
            for p in self.particles:
                p["y"] += p["vy"]
                p["x"] -= p["vy"] * 0.22
                if p["y"] > h + 20 or p["x"] < -20:
                    p["y"] = random.uniform(-40, -10)
                    p["x"] = random.uniform(0, w + 160)
                pygame.draw.line(
                    fx,
                    (186, 230, 253, p["alpha"]),
                    (int(p["x"]), int(p["y"])),
                    (int(p["x"] - 3), int(p["y"] + p["len"])),
                    1,
                )
            self.rare_timer -= 1
            if self.rare_timer <= 0 and self.rare_event is None:
                self.rare_event = {"x": random.uniform(60, w - 60), "y": random.uniform(h - 70, h - 18), "r": 2.0}
                self.rare_timer = random.randint(85, 160)
            if self.rare_event:
                self.rare_event["r"] += 0.45
                alpha = max(0, int(120 - self.rare_event["r"] * 3))
                if alpha <= 0:
                    self.rare_event = None
                else:
                    r = int(self.rare_event["r"])
                    pygame.draw.ellipse(
                        fx,
                        (186, 230, 253, alpha),
                        pygame.Rect(int(self.rare_event["x"] - r), int(self.rare_event["y"] - r // 3), r * 2, max(2, r // 2)),
                        1,
                    )

        elif effect == "deep_bubbles":
            for item in self.extras:
                if item["kind"] == "jelly":
                    item["phase"] += 0.035
                    item["y"] += item["vy"] - max(0.0, math.sin(item["phase"])) * 0.14
                    item["x"] += math.sin(item["phase"] * 0.5) * 0.18
                    if item["y"] < -70:
                        item["y"] = h + 65
                    _draw_jellyfish(fx, item["x"], item["y"], item["scale"], item["phase"])
                elif item["kind"] == "fish":
                    item["x"] += item["vx"]
                    item["phase"] += 0.14
                    item["y"] += math.sin(item["phase"] * 0.25) * 0.16
                    direction = 1 if item["vx"] > 0 else -1
                    if item["vx"] > 0 and item["x"] > w + 40:
                        item["x"] = -40
                    elif item["vx"] < 0 and item["x"] < -40:
                        item["x"] = w + 40
                    wag = math.sin(item["phase"]) * 2.5
                    _draw_fish(fx, item["x"], item["y"], item["size"], direction, wag, item["color"])

            for p in self.particles:
                p["y"] += p["vy"]
                p["x"] += math.sin(self.time * 1.1 + p["phase"]) * 0.3
                if p["y"] < -20:
                    p["y"] = h + 20
                    p["x"] = random.uniform(0, w)
                pygame.draw.circle(fx, (103, 232, 249, p["alpha"]), (int(p["x"]), int(p["y"])), int(p["r"]), width=1)

        elif effect == "circuit":
            for p in self.particles:
                p["x"] += p["dx"] * p["speed"]
                p["y"] += p["dy"] * p["speed"]
                p["dist"] += p["speed"]
                if p["dist"] >= p["step"]:
                    p["dist"] = 0.0
                    p["x"] = round(p["x"] / p["step"]) * p["step"]
                    p["y"] = round(p["y"] / p["step"]) * p["step"]
                    if random.random() < 0.45:
                        if p["dx"] != 0:
                            p["dx"], p["dy"] = 0, random.choice([-1, 1])
                        else:
                            p["dx"], p["dy"] = random.choice([-1, 1]), 0
                if not (-20 <= p["x"] <= w + 20 and -20 <= p["y"] <= h + 20):
                    p["x"] = random.randrange(0, w, p["step"])
                    p["y"] = random.randrange(0, h, p["step"])
                pygame.draw.circle(fx, (45, 212, 191, 65), (int(p["x"]), int(p["y"])), 7)
                pygame.draw.circle(fx, (167, 243, 208, 185), (int(p["x"]), int(p["y"])), 3)

        elif effect == "fireflies":
            for p in self.particles:
                p["x"] = (p["x"] + p["vx"]) % w
                p["y"] = (p["y"] + p["vy"]) % h
                p["phase"] += p["speed"]
                glow = int(28 + (math.sin(p["phase"]) * 0.5 + 0.5) * 168)
                pygame.draw.circle(fx, (250, 204, 21, glow // 3), (int(p["x"]), int(p["y"])), int(p["r"] * 2.5))
                pygame.draw.circle(fx, (254, 249, 195, glow), (int(p["x"]), int(p["y"])), int(p["r"]))

        elif effect == "storm":
            for p in self.particles:
                p["y"] += p["vy"]
                p["x"] -= p["vy"] * 0.34
                if p["y"] > h + 20 or p["x"] < -20:
                    p["y"] = random.uniform(-40, -10)
                    p["x"] = random.uniform(0, w + 220)
                pygame.draw.line(
                    fx,
                    (226, 218, 200, p["alpha"]),
                    (int(p["x"]), int(p["y"])),
                    (int(p["x"] - 6), int(p["y"] + p["len"])),
                    1,
                )
            self.rare_timer -= 1
            if self.rare_timer <= 0 and self.rare_event is None:
                side_x = random.choice([random.randint(65, 195), random.randint(w - 195, w - 65)])
                self.rare_event = {
                    "x": side_x,
                    "segments": _generate_lightning(side_x, 38, h - 150),
                    "life": 18,
                    "max_life": 18,
                }
                self.rare_timer = random.randint(220, 340)
            if self.rare_event:
                bolt = self.rare_event
                bolt["life"] -= 1
                ratio = max(0.0, bolt["life"] / bolt["max_life"])
                flash_a = int(75 * ratio)
                pygame.draw.circle(fx, (254, 240, 138, flash_a), (bolt["x"], 85), 145)
                glow_a = int(125 * ratio)
                core_a = int(245 * ratio)
                for p1, p2, width in bolt["segments"]:
                    pygame.draw.line(fx, (234, 179, 8, glow_a), p1, p2, width + 4)
                    pygame.draw.line(fx, (255, 251, 235, core_a), p1, p2, width)
                if bolt["life"] <= 0:
                    self.rare_event = None

        elif effect == "embers":
            for p in self.particles:
                p["y"] += p["vy"]
                p["x"] += math.sin(self.time * 1.6 + p["phase"]) * 0.45
                if p["y"] < -10:
                    p["y"] = h + 10
                    p["x"] = random.uniform(0, w)
                pygame.draw.circle(fx, (251, 146, 60, p["alpha"]), (int(p["x"]), int(p["y"])), int(p["r"]))

        elif effect == "bloodmoon":
            pulse = int(math.sin(self.time * 1.1) * 6)
            pygame.draw.circle(fx, (225, 29, 72, 24), (w - 122, 188), 86 + pulse)
            for p in self.particles:
                p["y"] += p["vy"]
                p["x"] += math.sin(self.time * 1.2 + p["phase"]) * 0.38
                if p["y"] < -10:
                    p["y"] = h + 10
                    p["x"] = random.uniform(0, w)
                pygame.draw.circle(fx, (*p["color"], p["alpha"]), (int(p["x"]), int(p["y"])), int(p["r"]))

        elif effect == "galaxy":
            gx, gy = 132.0, 275.0
            tilt = math.radians(-28)
            ct, st = math.cos(tilt), math.sin(tilt)
            for p in self.particles:
                p["angle"] += p["speed"]
                lx = math.cos(p["angle"]) * p["dist"]
                ly = math.sin(p["angle"]) * p["dist"] * 0.44
                rx = gx + lx * ct - ly * st
                ry = gy + lx * st + ly * ct
                pygame.draw.circle(fx, (*p["color"], p["alpha"]), (int(rx), int(ry)), int(p["r"]))

            self.rare_timer -= 1
            if self.rare_timer <= 0 and self.rare_event is None:
                self.rare_event = {
                    "x": random.uniform(w * 0.35, w * 0.94),
                    "y": random.uniform(22, h * 0.32),
                    "vx": -10.5,
                    "vy": 5.2,
                    "life": 30,
                }
                self.rare_timer = random.randint(210, 310)
            if self.rare_event:
                s = self.rare_event
                s["x"] += s["vx"]
                s["y"] += s["vy"]
                s["life"] -= 1
                alpha = max(0, int(235 * (s["life"] / 30)))
                pygame.draw.line(
                    fx,
                    (255, 245, 252, alpha),
                    (int(s["x"]), int(s["y"])),
                    (int(s["x"] - s["vx"] * 3.2), int(s["y"] - s["vy"] * 3.2)),
                    2,
                )
                if s["life"] <= 0:
                    self.rare_event = None

        screen.blit(fx, (0, 0))