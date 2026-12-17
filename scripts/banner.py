"""Draws assets/banner-{light,dark}.svg: scattered squares fall into rows, then a line checks every column."""
import math

COLS, ROWS, CELL, PITCH = 67, 6, 10, 18
W, H = (COLS - 1) * PITCH + CELL, (ROWS - 1) * PITCH + CELL


def rnd(i, salt):
    x = math.sin(i * 127.1 + salt * 311.7) * 43758.5453
    return x - math.floor(x)


def banner(ink, rest):
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Scattered data falls into rows and every row gets checked">',
        "<style>",
        f"rect{{width:{CELL}px;height:{CELL}px;fill:{ink};fill-opacity:.28;stroke:{ink};stroke-opacity:0;"
        "animation:fall 1.2s cubic-bezier(.16,1,.3,1) var(--f) backwards,check 3.4s linear var(--c) backwards}",
        "@keyframes fall{from{transform:translate(var(--x),var(--y))}}",
        f"@keyframes check{{0%{{fill-opacity:0;stroke-opacity:{rest}}}6%,70%{{fill-opacity:1;stroke-opacity:0}}100%{{fill-opacity:.28;stroke-opacity:0}}}}",
        "@media (prefers-reduced-motion:reduce){rect{animation:none}}",
        "</style>",
    ]
    for c in range(COLS):
        for r in range(ROWS):
            i = c * ROWS + r
            x, y = c * PITCH, r * PITCH
            dx = max(-x, min(W - CELL - x, (rnd(i, 1) - 0.5) * 260))
            dy = rnd(i, 2) * (H - CELL) - y
            out.append(
                f'<rect x="{x}" y="{y}" style="--x:{dx:.0f}px;--y:{dy:.0f}px;--f:{0.8 + rnd(i, 5) * 0.5:.2f}s;--c:{2.8 + c * 0.035:.2f}s"/>'
            )
    return "\n".join(out + ["</svg>", ""])


for name, ink, rest in [("light", "#0c0c0b", 0.35), ("dark", "#f0f0ec", 0.4)]:
    with open(f"assets/banner-{name}.svg", "w") as f:
        f.write(banner(ink, rest))
