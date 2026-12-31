import os, subprocess, imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont

FF = imageio_ffmpeg.get_ffmpeg_exe()
D = "/home/user/MoneyPrinterTurbo/class8_video/pilot"
W, H, FPS = 1920, 1080, 25
BG, WHITE, YELLOW, GREEN = (11, 31, 58), (255, 255, 255), (255, 214, 10), (46, 204, 113)
F_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def font(p, s): return ImageFont.truetype(p, s)

def base(progress="Question 1/11 · Chapter 1: A Square and a Cube"):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.text((80, 50), progress, font=font(F_REG, 34), fill=YELLOW)
    d.rectangle((80, 100, 80 + int(1760 * 1 / 11), 110), fill=YELLOW)
    d.rectangle((80 + int(1760 * 1 / 11), 100, 1840, 110), outline=WHITE, width=2)
    return im, d

def wrap(text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if f.getlength(t) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def draw_lines(d, lines, x, y, f, fill, gap=12):
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += f.size + gap
    return y

QUESTION = "In the following grid, all the circles follow the same theme. What will be the value of A + B?"
OPTIONS = ["a) 12", "b) 14", "c) 13", "d) 15"]
ANSWER_IDX = 2

def frame_question(opts_highlight=None, countdown=None, path=None):
    im, d = base()
    f_q = font(F_BOLD, 52)
    lines = wrap(QUESTION, f_q, 1700)
    y = draw_lines(d, lines, 80, 200, f_q, WHITE, 14)
    f_o = font(F_BOLD, 56)
    for i, o in enumerate(OPTIONS):
        col = WHITE
        box_fill = None
        if opts_highlight is not None and i == opts_highlight:
            box_fill = GREEN; col = WHITE
        x = 80 + (i % 2) * 860; yy = 520 + (i // 2) * 180
        d.rounded_rectangle((x, yy, x + 800, yy + 140), radius=22, outline=YELLOW if box_fill is None else GREEN,
                            width=4, fill=box_fill)
        d.text((x + 40, yy + 38), o, font=f_o, fill=col)
    if countdown is not None:
        d.text((1480, 860), str(countdown), font=font(F_BOLD, 260), fill=YELLOW)
        d.text((80, 900), "आपके पास 5 seconds हैं, सोचिए!", font=font(F_BOLD, 48), fill=WHITE)
    im.save(path)

def frame_explain(path):
    im, d = base()
    d.text((80, 200), "Correct answer: c) 13", font=font(F_BOLD, 64), fill=GREEN)
    lines = [
        "Hint: हर circle में उसके grey cells के digits के squares का sum लिखा है।",
        "Example: 4² + 3² = 16 + 9 = 25",
        "92 + B² = 117  →  B = 6",
        "B² + A² = 85  →  A = 7",
        "A + B = 7 + 6 = 13",
    ]
    d.text((80, 340), "Explanation (Hinglish subtitles)", font=font(F_REG, 34), fill=YELLOW)
    hint = wrap("Hint: har circle mein grey cells ke digits ke squares ka sum likha hai.", font(F_BOLD, 50), 1760)
    draw_lines(d, hint + [
        "Example: 4² + 3² = 16 + 9 = 25",
        "9² + B² = 117  →  B = 6",
        "B² + A² = 85  →  A = 7",
        "A + B = 7 + 6 = 13",
    ], 80, 420, font(F_BOLD, 50), WHITE, 20)
    im.save(path)

def frame_keypoint(path):
    im, d = base()
    d.rounded_rectangle((200, 380, 1720, 700), radius=30, outline=YELLOW, width=6, fill=(20, 52, 92))
    d.text((260, 420), "KEY POINT", font=font(F_BOLD, 48), fill=YELLOW)
    d.text((260, 500), "Sum of squares दिया हो तो unknown digit निकालो।", font=font(F_BOLD, 56), fill=WHITE)
    im.save(path)

def frame_title(path):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.text((120, 380), "Chapter 1: A Square and a Cube", font=font(F_BOLD, 96), fill=YELLOW)
    d.text((120, 520), "Computational Thinking · Class 8 · Question 1/11", font=font(F_REG, 50), fill=WHITE)
    im.save(path)

def still(img, dur, out):
    subprocess.run([FF, "-y", "-loglevel", "error", "-loop", "1", "-i", img, "-t", str(dur),
                    "-vf", f"fps={FPS},format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", out], check=True)

# frames
frame_title(f"{D}/f_title.png")
frame_question(path=f"{D}/f_q.png")
for n in range(5, 0, -1):
    frame_question(countdown=n, path=f"{D}/f_cd{n}.png")
frame_question(opts_highlight=ANSWER_IDX, path=f"{D}/f_ans.png")
frame_explain(f"{D}/f_exp.png")
frame_keypoint(f"{D}/f_kp.png")

# durations (seconds)
q_dur = 15.68 + 0.6        # question + options read
cd_dur = 5.0               # countdown (Hindi prompt plays over it)
ans_dur = 2.0              # highlight + ding
exp_dur = 25.04 + 0.6      # Hindi explanation
kp_dur = 4.0

segs = []
still(f"{D}/f_title.png", 2.5, f"{D}/s0.mp4"); segs.append(f"{D}/s0.mp4")
still(f"{D}/f_q.png", q_dur, f"{D}/s1.mp4"); segs.append(f"{D}/s1.mp4")
# countdown: 5 frames, each 1 sec
for i, n in enumerate(range(5, 0, -1)):
    still(f"{D}/f_cd{n}.png", 1.0, f"{D}/cd{i}.mp4"); segs.append(f"{D}/cd{i}.mp4")
still(f"{D}/f_ans.png", ans_dur, f"{D}/s3.mp4"); segs.append(f"{D}/s3.mp4")
still(f"{D}/f_exp.png", exp_dur, f"{D}/s4.mp4"); segs.append(f"{D}/s4.mp4")
still(f"{D}/f_kp.png", kp_dur, f"{D}/s5.mp4"); segs.append(f"{D}/s5.mp4")

with open(f"{D}/concat.txt", "w") as fh:
    for s in segs: fh.write(f"file '{s}'\n")
subprocess.run([FF, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{D}/concat.txt",
                "-c", "copy", f"{D}/video_only.mp4"], check=True)

total = sum([2.5, q_dur, 5.0, ans_dur, exp_dur, kp_dur])
# audio timeline: title silent; question at 2.5; countdown prompt at 2.5+q_dur; explanation at ans start
t_q = 2.5
t_cd = 2.5 + q_dur
t_exp = t_cd + cd_dur + ans_dur
t_ding = t_cd + cd_dur
ms = lambda t: int(t * 1000)
# background music: very low sine pad over whole length
bgm = f"{D}/bgm.wav"
subprocess.run([FF, "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                f"sine=frequency=220:duration={total}", "-f", "lavfi", "-i", f"sine=frequency=277:duration={total}",
                "-filter_complex", "[0][1]amix=inputs=2,volume=0.03", bgm], check=True)
# ding sound effect
ding = f"{D}/ding.wav"
subprocess.run([FF, "-y", "-loglevel", "error", "-f", "lavfi", "-i", "sine=frequency=1320:duration=0.8",
                "-af", "afade=t=out:st=0.2:d=0.6,volume=0.5", ding], check=True)

subprocess.run([FF, "-y", "-loglevel", "error",
    "-i", f"{D}/video_only.mp4",
    "-i", f"{D}/q1_question_en.mp3",
    "-i", f"{D}/q1_countdown_hi.mp3",
    "-i", f"{D}/q1_explain_hi.mp3",
    "-i", ding,
    "-i", bgm,
    "-filter_complex",
    f"[1]adelay={ms(t_q)}|{ms(t_q)},volume=1.0[a1];"
    f"[2]adelay={ms(t_cd)}|{ms(t_cd)},volume=1.0[a2];"
    f"[3]adelay={ms(t_exp)}|{ms(t_exp)},volume=1.0[a3];"
    f"[4]adelay={ms(t_ding)}|{ms(t_ding)},volume=0.6[a4];"
    f"[5]volume=0.5[a5];"
    f"[a1][a2][a3][a4][a5]amix=inputs=5:normalize=0,atrim=0:{total}[aout]",
    "-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest",
    f"{D}/Ch1_Q1_pilot.mp4"], check=True)
print("done", total)
