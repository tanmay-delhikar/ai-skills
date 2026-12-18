#!/usr/bin/env python3
"""Builds the demo GIFs in this folder. Everything shown is made-up sample data
(Jane Doe, example.com, fictional companies). Illustrative, not a real recording.
Usage: python3 make_demo.py   (needs Pillow)"""
from PIL import Image, ImageDraw, ImageFont
import os
HERE = os.path.dirname(os.path.abspath(__file__))
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 16)
FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 16)
W, H, LH, PAD = 900, 460, 22, 18
BG, FG, DIM, GRN, YEL, BLU, ORG = "#1e1e2e", "#e6e6e6", "#8a8fa3", "#7ee787", "#f2cc60", "#79c0ff", "#ff9d5c"

def frame(lines, title):
    im = Image.new("RGB", (W, H + 30), BG)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 30], fill="#2a2b3d")
    for i, c in enumerate(["#ff5f56", "#ffbd2e", "#27c93f"]):
        d.ellipse([12 + i * 20, 9, 22 + i * 20, 19], fill=c)
    d.text((W // 2 - len(title) * 4, 7), title, font=F, fill=DIM)
    y = 30 + PAD
    for text, col, bold in lines[-((H - 2 * PAD) // LH):]:
        d.text((PAD, y), text, font=FB if bold else F, fill=col)
        y += LH
    return im

def build(script, title, out):
    frames, durs, lines = [], [], []
    for kind, text, col, pause in script:
        if kind == "type":          # typed character by character
            for i in range(2, len(text) + 1, 3):
                frames.append(frame(lines + [("> " + text[:i] + "▌", FG, True)], title)); durs.append(40)
            lines.append(("> " + text, FG, True))
        else:
            lines.append((text, col, False))
        frames.append(frame(lines, title)); durs.append(pause)
    durs[-1] = 3500
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=durs, loop=0, optimize=True)
    print("wrote", out, len(frames), "frames")

START = [
 ("type", "/jobpilot:start", FG, 500),
 ("line", "Reading your resume: jane-doe-resume.pdf ... done", DIM, 700),
 ("line", "I filled in your details. Please confirm:", FG, 500),
 ("line", "  Name        Jane Doe", BLU, 250),
 ("line", "  Email       jane.doe@example.com", BLU, 250),
 ("line", "  Phone       +1 555 010 0199", BLU, 250),
 ("line", "  Location    Springfield", BLU, 600),
 ("line", "Is this right? (yes / change something)", YEL, 900),
 ("type", "yes", FG, 500),
 ("line", "A few things your resume can't tell me:", FG, 500),
 ("line", "  Which roles are you after?  -> Data analyst, remote or hybrid", GRN, 600),
 ("line", "  Do you need visa sponsorship?  -> No", GRN, 600),
 ("line", "Health check: files OK · answers OK · Chrome OK", GRN, 700),
 ("line", "Setup done. Next: /jobpilot:apply-job", GRN, 900),
]
APPLY = [
 ("type", "/jobpilot:apply-job", FG, 500),
 ("line", "Searching the boards you picked ...", DIM, 900),
 ("line", "Top 5 matches for you:", FG, 400),
 ("line", "  1. Data Analyst      · Northwind Labs    · fit 92%", BLU, 250),
 ("line", "  2. Junior Analyst    · Contoso Health    · fit 88%", BLU, 250),
 ("line", "  3. BI Analyst        · Fabrikam Retail   · fit 85%", BLU, 250),
 ("line", "  4. Reporting Analyst · Tailspin Travel   · fit 81%", BLU, 250),
 ("line", "  5. Data Associate    · Adventure Works   · fit 79%", BLU, 600),
 ("line", "Which one? (1-5)", YEL, 800),
 ("type", "1", FG, 500),
 ("line", "Filling the application in your Chrome ...", DIM, 600),
 ("line", "  page 1/3  contact details      done", GRN, 450),
 ("line", "  page 2/3  work history         done", GRN, 450),
 ("line", "  page 3/3  screening questions  done (1 guess, flagged)", GRN, 700),
 ("line", "FINAL REVIEW: Data Analyst at Northwind Labs", FG, 500),
 ("line", "  Resume: jane-doe-resume.pdf · Email: jane.doe@example.com", DIM, 300),
 ("line", "  \"Years of SQL?\" -> 4   (guess: please check)", ORG, 700),
 ("line", "Submit this application? (yes / no)", YEL, 900),
 ("type", "yes", FG, 500),
 ("line", "Submitted. Saved to your tracker. I'll remind you to follow up in 14 days.", GRN, 900),
]
if __name__ == "__main__":
    build(START, "jobpilot: first-time setup (sample data)", os.path.join(HERE, "setup.gif"))
    build(APPLY, "jobpilot: one application (sample data)", os.path.join(HERE, "apply.gif"))
