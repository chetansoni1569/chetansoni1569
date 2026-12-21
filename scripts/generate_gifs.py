#!/usr/bin/env python3
"""
Generate original dark cyberpunk pixel-art animated GIFs for Chetan Kumar Verma's GitHub profile.

Outputs:
  - assets/hero-workspace.gif (840x360)
  - assets/dev-mascot.gif     (360x360)
  - assets/tech-stack.gif     (360x360)
  - assets/footer-banner.gif  (840x110)
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)

# Color Palette: Deep Black, Charcoal, Purple, Electric Blue, Cyan
BG_BLACK = (8, 10, 18)
BG_CHARCOAL = (16, 20, 34)
BG_PANEL = (13, 16, 28)
GRID_LINE = (28, 34, 58)
PURPLE = (168, 85, 247)
PURPLE_DARK = (88, 28, 135)
PURPLE_DIM = (52, 24, 92)
BLUE = (59, 130, 246)
BLUE_DARK = (29, 78, 216)
CYAN = (34, 211, 238)
CYAN_DIM = (14, 116, 144)
GREEN_NEON = (52, 211, 153)
PINK_NEON = (244, 114, 182)
WHITE = (241, 245, 249)
MUTED = (148, 163, 184)
DARK_SLATE = (30, 41, 59)


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = (
        ["/System/Library/Fonts/Menlo.ttc", "/System/Library/Fonts/SFNSMono.ttf", "/System/Library/Fonts/Monaco.ttf"]
        if not bold
        else ["/System/Library/Fonts/Menlo.ttc", "/System/Library/Fonts/Supplemental/Courier New Bold.ttf", "/System/Library/Fonts/SFNSMono.ttf"]
    )
    for path in candidates:
        if os.path.exists(path):
            try:
                index = 1 if (path.endswith("Menlo.ttc") and bold) else 0
                return ImageFont.truetype(path, size, index=index)
            except Exception:
                try:
                    return ImageFont.truetype(path, size)
                except Exception:
                    continue
    return ImageFont.load_default()


def save_gif(frames: list[Image.Image], path: str, duration_ms: int = 90) -> None:
    """Convert RGBA/RGB frames cleanly into an optimized looping GIF with minimal flicker."""
    quantized = []
    # Build a single shared palette from evenly sampled frames for smooth playback & small size
    sample_w, sample_h = frames[0].size
    sample_indices = sorted(set([0, len(frames) // 4, len(frames) // 2, (3 * len(frames)) // 4, len(frames) - 1]))
    collage = Image.new("RGB", (sample_w, sample_h * len(sample_indices)))
    for idx, fi in enumerate(sample_indices):
        collage.paste(frames[fi].convert("RGB"), (0, idx * sample_h))
    palette_img = collage.quantize(colors=128, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)

    for fr in frames:
        q = fr.convert("RGB").quantize(palette=palette_img, dither=Image.Dither.NONE)
        quantized.append(q)

    quantized[0].save(
        path,
        save_all=True,
        append_images=quantized[1:],
        duration=duration_ms,
        loop=0,
        optimize=True,
        disposal=2,
    )
    size_kb = os.path.getsize(path) / 1024.0
    print(f"Saved {os.path.basename(path)}: {len(frames)} frames, {frames[0].size}, {size_kb:.1f} KB")


def draw_pixel_rect(draw: ImageDraw.ImageDraw, x: int, y: int, w: int, h: int, fill, outline=None):
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=fill, outline=outline)


def generate_hero_workspace():
    """
    GIF 1: Hero Coding Workspace (840x360)
    Left half: Pixel-art dark futuristic room with developer coding on 3 glowing monitors,
    animated code lines, neural waveform, RGB keyboard, steaming mug, window city skyline.
    Right half: Cyberpunk HUD displaying name, headline, and animated typing lines.
    """
    W, H = 840, 360
    # Low-res pixel art scene for left/background (420x180 -> scaled 2x to 840x360)
    PW, PH = 420, 180

    typing_lines = [
        "Building intelligent applications.",
        "Exploring Artificial Intelligence.",
        "Contributing to Open Source.",
        "Solving problems with code.",
        "Turning ideas into real-world products.",
    ]

    # Timeline: 5 lines * 15 frames = 75 frames @ 95ms (~7.1s loop)
    frames_per_line = 15
    total_frames = len(typing_lines) * frames_per_line

    f_title = load_font(23, bold=True)
    f_sub = load_font(12, bold=True)
    f_type = load_font(13, bold=True)
    f_hud = load_font(10, bold=False)

    frames = []

    # Precompute star positions
    stars = [(18 + (i * 37) % 165, 16 + (i * 23) % 52, i % 3) for i in range(18)]

    for f in range(total_frames):
        # 1. Draw crisp 2x pixel-art background & workstation on 420x180
        px = Image.new("RGB", (PW, PH), BG_BLACK)
        pd = ImageDraw.Draw(px)

        # Subtle dark gradient wall + horizontal cyber scanlines
        for y in range(0, 132, 2):
            c_shift = int(8 + (y / 132) * 8)
            pd.line([(0, y), (PW, y)], fill=(c_shift, c_shift + 2, c_shift + 12))

        # Perspective neon floor grid (y = 132..179)
        draw_pixel_rect(pd, 0, 132, PW, 48, (10, 12, 22))
        pd.line([(0, 132), (PW, 132)], fill=PURPLE_DARK)
        for gy in [138, 146, 156, 168]:
            pd.line([(0, gy), (PW, gy)], fill=(24, 28, 50))
        for gx in range(-60, PW + 60, 28):
            pd.line([(gx, 132), (gx + (gx - PW // 2) // 2, PH)], fill=(24, 28, 50))

        # Futuristic dark window on left wall (x=14..186, y=14..82)
        draw_pixel_rect(pd, 12, 12, 176, 72, (6, 8, 16), outline=DARK_SLATE)
        draw_pixel_rect(pd, 14, 14, 172, 68, (7, 10, 22))
        # City skyline silhouettes inside window
        buildings = [
            (18, 46, 14, 36), (34, 38, 16, 44), (52, 50, 12, 32),
            (66, 32, 18, 50), (86, 44, 15, 38), (103, 28, 16, 54),
            (121, 40, 20, 42), (143, 34, 16, 48), (161, 48, 20, 34),
        ]
        for idx, (bx, by, bw, bh) in enumerate(buildings):
            draw_pixel_rect(pd, bx, by, bw, bh, (15, 20, 38))
            # Blinking skyline windows
            for wy in range(by + 4, by + bh - 4, 5):
                for wx in range(bx + 3, bx + bw - 3, 4):
                    if (wx + wy + idx) % 3 == 0:
                        col = CYAN_DIM if (idx + f // 6) % 4 == 0 else (45, 58, 96)
                        pd.point((wx, wy), fill=col)
            # Rooftop beacon
            if idx in (3, 5, 7) and ((f // 8 + idx) % 2 == 0):
                pd.point((bx + bw // 2, by - 2), fill=PINK_NEON if idx == 5 else CYAN)

        # Twinkling stars in night sky
        for sx, sy, sp in stars:
            if sy < 42:
                blink = (f // 6 + sp) % 3
                scol = CYAN if blink == 0 else (PURPLE if blink == 1 else (90, 105, 150))
                pd.point((sx, sy), fill=scol)

        # Floating neon wall shelf with pixel bonsai/LED strip
        draw_pixel_rect(pd, 16, 94, 48, 4, (36, 42, 68))
        pd.line([(16, 98), (64, 98)], fill=PURPLE if (f % 16 < 8) else BLUE)
        # Tiny neon trophy / cube on shelf
        draw_pixel_rect(pd, 24, 86, 8, 8, PURPLE_DARK, outline=CYAN)
        draw_pixel_rect(pd, 40, 88, 12, 6, (22, 101, 52))
        draw_pixel_rect(pd, 42, 83, 8, 5, GREEN_NEON)

        # Ambient monitor glow on wall behind desk
        glow_pulse = 0.7 + 0.3 * math.sin(f * 0.15)
        for rad, col in [(42, (20, 22, 48)), (28, (24, 34, 68))]:
            pd.ellipse([98 - rad, 70 - rad // 2, 98 + rad, 70 + rad // 2], fill=col)

        # Futuristic Desk (x=14..198, y=126..158)
        draw_pixel_rect(pd, 16, 128, 180, 7, (28, 34, 56), outline=(55, 65, 100))
        # Desk legs
        draw_pixel_rect(pd, 22, 135, 6, 36, (20, 24, 40))
        draw_pixel_rect(pd, 184, 135, 6, 36, (20, 24, 40))
        # Under-desk RGB neon strip
        rgb_shift = (f * 6) % 3
        strip_col = CYAN if rgb_shift == 0 else (PURPLE if rgb_shift == 1 else BLUE)
        pd.line([(28, 135), (184, 135)], fill=strip_col)

        # PC Tower on right side of desk (x=172..192, y=94..128)
        draw_pixel_rect(pd, 172, 94, 20, 34, (18, 22, 36), outline=(60, 72, 110))
        # Spinning / pulsing RGB fans inside tempered glass
        fan_col = CYAN if (f % 12 < 6) else PURPLE
        pd.ellipse([176, 99, 186, 109], outline=fan_col)
        pd.ellipse([176, 113, 186, 123], outline=BLUE if (f % 12 < 6) else CYAN)
        # Spinning fan blades
        blade_off = f % 4
        pd.line([(181 - (2 if blade_off < 2 else 0), 104), (181 + (2 if blade_off < 2 else 0), 104)], fill=WHITE)
        pd.line([(181, 118 - (2 if blade_off % 2 == 0 else 0)), (181, 118 + (2 if blade_off % 2 == 0 else 0))], fill=WHITE)

        # Left Monitor (angled code screen: x=26..66, y=82..116)
        draw_pixel_rect(pd, 26, 82, 40, 34, (10, 14, 26), outline=BLUE)
        draw_pixel_rect(pd, 44, 116, 4, 12, (40, 48, 74))
        # Scrolling syntax-highlighted code lines on Left Monitor
        code_colors = [CYAN, PURPLE, GREEN_NEON, BLUE, PINK_NEON, WHITE]
        for row in range(6):
            ry = 87 + row * 4
            scroll_idx = (row + f // 4) % 8
            lw = 10 + ((scroll_idx * 7) % 20)
            ccol = code_colors[(row + f // 8) % len(code_colors)]
            pd.line([(30, ry), (30 + lw, ry)], fill=ccol)
            if lw < 22:
                pd.line([(32 + lw, ry), (32 + lw + 6, ry)], fill=MUTED)

        # Center Main Monitor (x=70..130, y=74..116)
        draw_pixel_rect(pd, 70, 74, 60, 42, (9, 13, 25), outline=CYAN)
        draw_pixel_rect(pd, 96, 116, 8, 12, (45, 55, 85))
        draw_pixel_rect(pd, 86, 126, 28, 2, (70, 82, 120))
        # Header bar inside center monitor
        draw_pixel_rect(pd, 72, 76, 56, 5, (22, 28, 52))
        pd.point((74, 78), fill=PINK_NEON)
        pd.point((77, 78), fill=CYAN)
        pd.point((80, 78), fill=GREEN_NEON)
        # Neural waveform & RAG graph pulsing inside center monitor
        for wx in range(74, 126, 2):
            wy = 94 + int(5 * math.sin((wx * 0.25) + f * 0.35))
            pd.point((wx, wy), fill=CYAN)
            pd.point((wx, wy + 1), fill=BLUE_DARK)
        # Live terminal bars below waveform
        for bar_i in range(5):
            bx = 76 + bar_i * 10
            bh = 3 + ((f // 3 + bar_i * 2) % 8)
            draw_pixel_rect(pd, bx, 112 - bh, 6, bh, PURPLE if bar_i % 2 == 0 else CYAN)

        # Right Vertical Monitor (git / AI tokens: x=134..166, y=78..116)
        draw_pixel_rect(pd, 134, 78, 32, 38, (10, 14, 26), outline=PURPLE)
        draw_pixel_rect(pd, 148, 116, 4, 12, (40, 48, 74))
        for row in range(7):
            ry = 83 + row * 4
            on = ((row + f // 3) % 3) != 0
            col = GREEN_NEON if (row % 3 == 0) else (CYAN if on else PURPLE_DIM)
            pd.line([(138, ry), (146 + ((row * 5 + f // 5) % 14), ry)], fill=col)

        # Steaming Coffee Mug on desk (x=34..42, y=120..128)
        draw_pixel_rect(pd, 34, 121, 8, 7, WHITE)
        draw_pixel_rect(pd, 42, 123, 2, 3, WHITE)
        steam_off = (f // 4) % 3
        pd.point((36, 118 - steam_off), fill=MUTED)
        pd.point((39, 117 - ((steam_off + 1) % 3)), fill=CYAN_DIM)

        # Mechanical RGB Keyboard & Mouse on desk
        draw_pixel_rect(pd, 78, 125, 36, 3, (35, 42, 68))
        for kx in range(80, 112, 3):
            kcol = CYAN if ((kx + f) % 9 < 3) else (PURPLE if ((kx + f) % 9 < 6) else BLUE)
            pd.point((kx, 126), fill=kcol)
        draw_pixel_rect(pd, 120, 125, 7, 3, (50, 60, 90))

        # Pixel-Art Developer sitting in foreground (back/3-quarter view at desk, x=76..120, y=94..170)
        bob = 1 if (f % 16 >= 8) else 0
        # Ergonomic gaming chair back + neon trim
        draw_pixel_rect(pd, 82, 108 + bob, 32, 38, (22, 26, 44), outline=PURPLE)
        draw_pixel_rect(pd, 86, 112 + bob, 24, 6, (34, 40, 66))
        # Chair stem & base
        draw_pixel_rect(pd, 96, 146, 4, 18, (60, 70, 95))
        draw_pixel_rect(pd, 82, 164, 32, 4, (50, 58, 82))
        # Developer hoodie & shoulders
        draw_pixel_rect(pd, 84, 114 + bob, 28, 26, (44, 30, 82))
        # Hoodie neon stripe
        pd.line([(85, 118 + bob), (110, 118 + bob)], fill=CYAN_DIM)
        # Developer head + dark hair + headphones with cyan glow
        draw_pixel_rect(pd, 89, 95 + bob, 18, 18, (210, 165, 135))  # skin
        draw_pixel_rect(pd, 88, 92 + bob, 20, 8, (20, 22, 34))      # hair
        draw_pixel_rect(pd, 89, 90 + bob, 16, 4, (28, 32, 48))
        # Headphones
        draw_pixel_rect(pd, 86, 97 + bob, 4, 9, (30, 36, 54), outline=CYAN)
        draw_pixel_rect(pd, 106, 97 + bob, 4, 9, (30, 36, 54), outline=CYAN)
        pd.line([(88, 91 + bob), (108, 91 + bob)], fill=CYAN)
        # Animated typing arms/hands moving slightly
        hand_l = 1 if (f % 6 < 3) else 0
        hand_r = 0 if (f % 6 < 3) else 1
        draw_pixel_rect(pd, 78, 122 + hand_l, 8, 5, (58, 38, 106))
        draw_pixel_rect(pd, 110, 122 + hand_r, 8, 5, (58, 38, 106))

        # Subtle HUD frame on right half (in pixel space x=204..408, y=12..168)
        draw_pixel_rect(pd, 204, 12, 204, 156, (11, 14, 26), outline=(45, 58, 105))
        # Corner cyberpunk brackets
        for cx, cy, dx, dy in [(204, 12, 10, 10), (407, 12, -10, 10), (204, 167, 10, -10), (407, 167, -10, -10)]:
            pd.line([(cx, cy), (cx + dx, cy)], fill=CYAN, width=1)
            pd.line([(cx, cy), (cx, cy + dy)], fill=CYAN, width=1)

        # Upscale 2x using NEAREST to 840x360
        canvas = px.resize((W, H), Image.Resampling.NEAREST)
        cd = ImageDraw.Draw(canvas)

        # 2. Draw razor-sharp HUD typography on right panel (x=428..800)
        rx = 434
        # Top status pill
        cd.rounded_rectangle([rx, 42, rx + 215, 64], radius=4, fill=(24, 30, 56), outline=PURPLE)
        dot_col = GREEN_NEON if (f % 10 < 7) else CYAN
        cd.ellipse([rx + 10, 49, rx + 18, 57], fill=dot_col)
        cd.text((rx + 26, 46), "SYSTEM ONLINE // CHE-1569", font=f_hud, fill=CYAN)

        # Greeting & Name
        cd.text((rx, 82), "Hi, I'm", font=f_sub, fill=PURPLE)
        cd.text((rx, 102), "Chetan Kumar Verma", font=f_title, fill=WHITE)

        # Accent divider line
        cd.line([(rx, 138), (rx + 356, 138)], fill=PURPLE_DARK, width=2)
        prog_x = rx + ((f * 12) % 320)
        cd.line([(prog_x, 138), (min(rx + 356, prog_x + 48), 138)], fill=CYAN, width=2)

        # Professional headline (wrapped cleanly in 2 lines)
        cd.text((rx, 152), "Software Developer | AI & ML Enthusiast", font=f_sub, fill=CYAN)
        cd.text((rx, 170), "Open Source Contributor", font=f_sub, fill=BLUE)

        # Animated typing terminal box
        cd.rounded_rectangle([rx, 206, rx + 368, 274], radius=6, fill=(8, 10, 20), outline=(45, 60, 105))
        cd.text((rx + 12, 214), "$ ./status --live", font=f_hud, fill=MUTED)

        line_idx = f // frames_per_line
        sub_f = f % frames_per_line
        target_text = typing_lines[line_idx]
        # Type out over first 9 frames, hold for 6 frames
        if sub_f < 9:
            chars = max(1, int(len(target_text) * (sub_f + 1) / 9))
        else:
            chars = len(target_text)
        shown = target_text[:chars]
        cursor = "_" if (f % 4 < 2) else " "
        cd.text((rx + 12, 238), f"> {shown}{cursor}", font=f_type, fill=GREEN_NEON)

        # Bottom mini telemetry pills inside HUD
        cd.text((rx, 296), "B.Tech CSE (AI & ML)  |  RAG & Full-Stack", font=f_hud, fill=MUTED)
        # Animated audio/CPU equalizer bars
        for ei in range(16):
            eh = 4 + int(10 * abs(math.sin(f * 0.35 + ei * 0.6)))
            ex = rx + ei * 10
            ecol = CYAN if ei % 3 == 0 else (PURPLE if ei % 3 == 1 else BLUE)
            cd.rectangle([ex, 326 - eh, ex + 6, 326], fill=ecol)

        frames.append(canvas)

    save_gif(frames, os.path.join(ASSETS_DIR, "hero-workspace.gif"), duration_ms=90)


def generate_dev_mascot():
    """
    GIF 2: Cyberpunk Pixel-Art Developer Mascot (360x360)
    Floating cyber-bot / tech-mage mascot with glowing animated visor,
    orbiting code runes, neon circuit pedestal.
    """
    W, H = 360, 360
    PW, PH = 120, 120  # 3x pixel-art upscale
    total_frames = 24
    f_lbl = load_font(12, bold=True)
    frames = []

    for f in range(total_frames):
        px = Image.new("RGB", (PW, PH), BG_BLACK)
        pd = ImageDraw.Draw(px)

        # Subtle background radial glow & corner grid
        for i in range(0, PW, 10):
            pd.line([(i, 0), (i, PH)], fill=(14, 17, 30))
            pd.line([(0, i), (PW, i)], fill=(14, 17, 30))

        pd.ellipse([22, 18, 98, 94], fill=(18, 16, 40))
        pd.ellipse([32, 28, 88, 84], fill=(24, 22, 54))

        # Hovering bob offset
        bob = round(2.5 * math.sin(2 * math.pi * f / total_frames))

        # Neon holographic pedestal at bottom
        ped_col = CYAN if (f % 8 < 4) else PURPLE
        pd.ellipse([30, 94, 90, 106], outline=PURPLE_DARK)
        pd.ellipse([36, 96, 84, 104], outline=ped_col)
        # Rising holo beam
        pd.line([(42, 98), (46, 76 + bob)], fill=CYAN_DIM)
        pd.line([(78, 98), (74, 76 + bob)], fill=CYAN_DIM)

        # Mascot Robot/Cyber-Dev Body (centered at x=60)
        # Cape / Techwear Hoodie Torso
        draw_pixel_rect(pd, 44, 58 + bob, 32, 24, (36, 26, 72), outline=PURPLE)
        draw_pixel_rect(pd, 50, 62 + bob, 20, 16, (20, 26, 46))
        # Chest reactor core
        core_col = CYAN if (f % 6 < 3) else GREEN_NEON
        draw_pixel_rect(pd, 56, 66 + bob, 8, 6, core_col)
        draw_pixel_rect(pd, 58, 68 + bob, 4, 2, WHITE)

        # Arms & floating keyboard/holo pad
        arm_off = 1 if (f % 8 < 4) else 0
        draw_pixel_rect(pd, 36, 60 + bob + arm_off, 8, 14, (46, 34, 92), outline=BLUE)
        draw_pixel_rect(pd, 76, 60 + bob - arm_off, 8, 14, (46, 34, 92), outline=BLUE)

        # Head / Cyber Helmet + Hoodie
        draw_pixel_rect(pd, 41, 28 + bob, 38, 30, (28, 32, 54), outline=CYAN)
        # Antennae with blinking tip
        draw_pixel_rect(pd, 44, 20 + bob, 3, 8, PURPLE)
        draw_pixel_rect(pd, 73, 20 + bob, 3, 8, PURPLE)
        tip_col = PINK_NEON if (f % 6 < 3) else CYAN
        draw_pixel_rect(pd, 44, 18 + bob, 3, 3, tip_col)
        draw_pixel_rect(pd, 73, 18 + bob, 3, 3, tip_col)

        # Glowing Visor Screen
        draw_pixel_rect(pd, 45, 34 + bob, 30, 18, (8, 12, 24), outline=BLUE)

        # Animated Visor Eyes (cycle: happy -> blink -> `>_` code eyes)
        phase = f % 24
        if phase in (10, 11):  # blink
            pd.line([(50, 43 + bob), (56, 43 + bob)], fill=CYAN)
            pd.line([(64, 43 + bob), (70, 43 + bob)], fill=CYAN)
        elif phase >= 16:  # `>_` terminal eyes
            pd.point((50, 40 + bob), fill=GREEN_NEON)
            pd.point((51, 41 + bob), fill=GREEN_NEON)
            pd.point((52, 42 + bob), fill=GREEN_NEON)
            pd.point((51, 43 + bob), fill=GREEN_NEON)
            pd.point((50, 44 + bob), fill=GREEN_NEON)
            pd.line([(63, 45 + bob), (69, 45 + bob)], fill=GREEN_NEON)
        else:  # glowing pixel eyes
            draw_pixel_rect(pd, 50, 40 + bob, 5, 6, CYAN)
            draw_pixel_rect(pd, 65, 40 + bob, 5, 6, CYAN)
            pd.point((51, 41 + bob), fill=WHITE)
            pd.point((66, 41 + bob), fill=WHITE)

        # Orbiting floating pixel sparks / data cubes
        for orb_i, ocol in enumerate([CYAN, PURPLE, GREEN_NEON, BLUE]):
            ang = (2 * math.pi * f / total_frames) + orb_i * (math.pi / 2)
            ox = int(60 + 44 * math.cos(ang))
            oy = int(56 + 16 * math.sin(ang))
            draw_pixel_rect(pd, ox - 2, oy - 2, 5, 5, ocol)

        canvas = px.resize((W, H), Image.Resampling.NEAREST)
        cd = ImageDraw.Draw(canvas)
        cd.rounded_rectangle([18, 14, W - 18, H - 14], radius=12, outline=PURPLE_DARK, width=2)
        cd.text((28, 22), "DEV_BOT // CV-01", font=f_lbl, fill=CYAN)
        cd.text((28, H - 36), "STATUS: CODING & LEARNING", font=f_lbl, fill=MUTED)
        frames.append(canvas)

    save_gif(frames, os.path.join(ASSETS_DIR, "dev-mascot.gif"), duration_ms=100)


def generate_tech_stack_art():
    """
    GIF 3: Tech Stack Animated Artwork (360x360)
    Quantum AI/Code CPU core with pulsing circuit traces, racing data packets,
    and lighting-up tech nodes (PY, JS, AI, C++, DB, GIT).
    """
    W, H = 360, 360
    PW, PH = 120, 120
    total_frames = 24
    f_node = load_font(12, bold=True)
    f_core = load_font(13, bold=True)
    frames = []

    nodes = [
        ("PY", 22, 24, CYAN),
        ("JS", 98, 24, (250, 204, 21)),
        ("AI", 18, 60, PURPLE),
        ("DB", 102, 60, GREEN_NEON),
        ("C++", 22, 96, BLUE),
        ("GIT", 98, 96, PINK_NEON),
    ]

    for f in range(total_frames):
        px = Image.new("RGB", (PW, PH), BG_BLACK)
        pd = ImageDraw.Draw(px)

        # Subtle diagonal cyber grid
        for i in range(0, PW, 12):
            pd.line([(i, 0), (i, PH)], fill=(13, 16, 28))
            pd.line([(0, i), (PW, i)], fill=(13, 16, 28))

        cx, cy = 60, 60

        # Circuit traces from center chip to each node + animated data packet
        for idx, (_, nx, ny, ncol) in enumerate(nodes):
            mid_x = cx + (18 if nx > cx else -18)
            pd.line([(cx, cy), (mid_x, cy), (nx, ny)], fill=(36, 46, 76))
            # Moving bright packet along trace
            t = ((f + idx * 4) % 12) / 12.0
            if t < 0.4:
                p = t / 0.4
                px_pt = int(cx + (mid_x - cx) * p)
                py_pt = cy
            else:
                p = (t - 0.4) / 0.6
                px_pt = int(mid_x + (nx - mid_x) * p)
                py_pt = int(cy + (ny - cy) * p)
            draw_pixel_rect(pd, px_pt - 1, py_pt - 1, 3, 3, ncol)

            # Node box
            active = (f // 4) % len(nodes) == idx
            border = ncol if active else (50, 62, 96)
            fill = (24, 30, 56) if active else (14, 18, 32)
            draw_pixel_rect(pd, nx - 11, ny - 8, 22, 16, fill, outline=border)

        # Central CPU/AI Core Chip
        pulse = 1 if (f % 8 < 4) else 0
        # Pins around chip
        for p_off in range(-10, 12, 4):
            pd.line([(cx + p_off, cy - 18), (cx + p_off, cy - 15)], fill=CYAN if pulse else PURPLE)
            pd.line([(cx + p_off, cy + 15), (cx + p_off, cy + 18)], fill=CYAN if pulse else PURPLE)
            pd.line([(cx - 18, cy + p_off), (cx - 15, cy + p_off)], fill=BLUE)
            pd.line([(cx + 15, cy + p_off), (cx + 18, cy + p_off)], fill=BLUE)

        draw_pixel_rect(pd, cx - 15, cy - 15, 30, 30, (18, 22, 42), outline=CYAN if pulse else PURPLE)
        draw_pixel_rect(pd, cx - 11, cy - 11, 22, 22, (28, 20, 58), outline=BLUE)

        canvas = px.resize((W, H), Image.Resampling.NEAREST)
        cd = ImageDraw.Draw(canvas)

        # Crisp centered labels on scaled nodes & core
        for label, nx, ny, ncol in nodes:
            sx, sy = nx * 3, ny * 3
            bbox = cd.textbbox((0, 0), label, font=f_node)
            tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
            cd.text((sx - tw // 2, sy - th // 2 - 1), label, font=f_node, fill=ncol)

        for label, dy, col in [("STACK", -10, WHITE), ("CORE", 8, CYAN)]:
            bbox = cd.textbbox((0, 0), label, font=f_core)
            tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
            cd.text((cx * 3 - tw // 2, cy * 3 + dy - th // 2), label, font=f_core, fill=col)

        cd.rounded_rectangle([14, 14, W - 14, H - 14], radius=12, outline=BLUE_DARK, width=2)
        frames.append(canvas)

    save_gif(frames, os.path.join(ASSETS_DIR, "tech-stack.gif"), duration_ms=100)


def generate_footer_banner():
    """
    GIF 4: Subtle Animated Coding Footer Visual (840x110)
    Dark cyberpunk terminal pulse + synthwave grid + glowing status line.
    """
    W, H = 840, 110
    total_frames = 24
    f_main = load_font(13, bold=True)
    f_sub = load_font(11, bold=False)
    frames = []

    for f in range(total_frames):
        img = Image.new("RGB", (W, H), BG_BLACK)
        d = ImageDraw.Draw(img)

        # Subtle background horizontal scanlines
        for y in range(0, H, 4):
            d.line([(0, y), (W, y)], fill=(12, 15, 26))

        # Outer neon frame
        d.rounded_rectangle([6, 6, W - 7, H - 7], radius=10, fill=(11, 14, 24), outline=PURPLE_DARK, width=2)

        # Animated laser scan accent along top border
        scan_x = 20 + ((f * 34) % (W - 120))
        d.line([(scan_x, 6), (scan_x + 80, 6)], fill=CYAN, width=2)
        d.line([(W - scan_x - 80, H - 7), (W - scan_x, H - 7)], fill=BLUE, width=2)

        # Left audio/code pulse bars
        for i in range(9):
            bh = 8 + int(18 * abs(math.sin(f * 0.26 + i * 0.55)))
            bx = 26 + i * 9
            col = CYAN if i % 3 == 0 else (PURPLE if i % 3 == 1 else BLUE)
            d.rectangle([bx, 55 - bh // 2, bx + 5, 55 + bh // 2], fill=col)

        # Center terminal text (centered cleanly between pulse bars)
        cursor = "_" if (f % 4 < 2) else " "
        prompt = "~/chetansoni1569 $ "
        cmd = f'echo "Building today. Innovating tomorrow."{cursor}'
        pw = d.textbbox((0, 0), prompt, font=f_main)[2]
        cw = d.textbbox((0, 0), cmd, font=f_main)[2]
        start_x = (W - (pw + cw)) // 2
        d.text((start_x, 30), prompt, font=f_main, fill=PURPLE)
        d.text((start_x + pw, 30), cmd, font=f_main, fill=CYAN)

        sub_txt = "Always learning. Always building. Always improving."
        sw = d.textbbox((0, 0), sub_txt, font=f_sub)[2]
        d.text(((W - sw) // 2, 62), sub_txt, font=f_sub, fill=MUTED)

        # Right mirrored pulse bars
        for i in range(9):
            bh = 8 + int(18 * abs(math.cos(f * 0.26 + i * 0.55)))
            bx = W - 106 + i * 9
            col = BLUE if i % 3 == 0 else (CYAN if i % 3 == 1 else PURPLE)
            d.rectangle([bx, 55 - bh // 2, bx + 5, 55 + bh // 2], fill=col)

        frames.append(img)

    save_gif(frames, os.path.join(ASSETS_DIR, "footer-banner.gif"), duration_ms=100)


if __name__ == "__main__":
    generate_hero_workspace()
    generate_dev_mascot()
    generate_tech_stack_art()
    generate_footer_banner()
