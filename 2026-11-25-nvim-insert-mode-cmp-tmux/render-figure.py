"""Render the trimmed process listing quoted in index.md (requires Pillow)."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

out = Path(__file__).with_name("featured-image.png")
fonts = Path("/usr/share/fonts/truetype/dejavu")
mono = ImageFont.truetype(str(fonts / "DejaVuSansMono.ttf"), 20)
label = ImageFont.truetype(str(fonts / "DejaVuSansMono-Bold.ttf"), 21)
rows = (
    "  PID  PPID WCHAN                 COMMAND",
    "43971 43970 pipe_wait             nvim --embed nord-status-content.conf",
    "44758 43971 poll_schedule_timeout tmux list-panes -F #{pane_id} -a",
)
width = round(max(mono.getlength(row) for row in rows)) + 64
canvas = Image.new("RGB", (width, 176), "#151b23")
draw = ImageDraw.Draw(canvas)
draw.text((32, 20), "Process listing (excerpt)", font=label, fill="#f0f4f8")
draw.rectangle((21, 122, width - 21, 155), outline="#ff727c", width=3)
for i, row in enumerate(rows):
    draw.text((32, 60 + 34 * i), row, font=mono, fill="#c7d1de" if i == 0 else "#f0f4f8")
canvas.save(out, optimize=True)
