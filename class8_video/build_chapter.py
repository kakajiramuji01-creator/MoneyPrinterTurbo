"""Builds one chapter video from a JSON spec.
Per question: question+options (English VO) -> 5s countdown (Hindi VO) -> green answer + ding
-> Hindi explanation (Hinglish on-screen) -> Key Point box. Low-volume background tone throughout."""
import json, re, subprocess, sys, os
import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont

FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H, FPS = 1920, 1080, 25
BG, WHITE, YELLOW, GREEN = (11, 31, 58), (255, 255, 255), (255, 214, 10), (46, 204, 113)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F = lambda p, s: ImageFont.truetype(p, s)
LETTERS = "ABCD"

def dur(path):
    out = subprocess.run([FF, "-i", path], capture_output=True, text=True).stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", out)
    return int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])

def wrap(text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if f.getlength(t) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def lines_at(d, lines, x, y, f, fill, gap):
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill); y += f.size + gap
    return y

def base(n, total, chapter):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.text((80, 50), f"Question {n}/{total} · {chapter}", font=F(FR, 34), fill=YELLOW)
    x = 80 + int(1760 * n / total)
    d.rectangle((80, 100, x, 110), fill=YELLOW)
    d.rectangle((x, 100, 1840, 110), outline=WHITE, width=2)
    return im, d

def frame_question(q, n, total, ch, countdown=None, highlight=None, path=None):
    im, d = base(n, total, ch)
    fq = F(FB, 50)
    y = lines_at(d, wrap(q["question"], fq, 1740), 80, 180, fq, WHITE, 14)
    fo = F(FB, 54)
    for i, opt in enumerate(q["options"]):
        x = 80 + (i % 2) * 860; yy = 560 + (i // 2) * 190
        fill = GREEN if highlight == i else None
        d.rounded_rectangle((x, yy, x + 800, yy + 150), radius=22,
                            outline=GREEN if highlight == i else YELLOW, width=4, fill=fill)
        lines = wrap(f"{LETTERS[i]}) {opt}", fo, 720)
        lines_at(d, lines, x + 40, yy + 40, fo, WHITE, 6)
    if countdown is not None:
        d.text((1640, 880), str(countdown), font=F(FB, 150), fill=YELLOW)
        d.text((80, 1000), "Aapke paas 5 seconds hain, sochiye!", font=F(FB, 44), fill=WHITE)
    im.save(path)

def frame_explain(q, n, total, ch, path):
    im, d = base(n, total, ch)
    d.text((80, 170), f"Correct answer: {LETTERS[q['answer']]}) {q['options'][q['answer']]}",
           font=F(FB, 60), fill=GREEN)
    d.text((80, 290), "Explanation (Hinglish subtitles)", font=F(FR, 34), fill=YELLOW)
    lines = []
    for s in q["explain_sub"]:
        lines += wrap(s, F(FB, 46), 1760)
    lines_at(d, lines, 80, 380, F(FB, 46), WHITE, 16)
    im.save(path)

def frame_key(q, n, total, ch, path):
    im, d = base(n, total, ch)
    d.rounded_rectangle((180, 360, 1740, 720), radius=30, outline=YELLOW, width=6, fill=(20, 52, 92))
    d.text((240, 400), "KEY POINT", font=F(FB, 48), fill=YELLOW)
    lines = wrap(q["key"], F(FB, 52), 1400)
    lines_at(d, lines, 240, 480, F(FB, 52), WHITE, 14)
    im.save(path)

def frame_title(title, sub, path):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.text((120, 380), title, font=F(FB, 96), fill=YELLOW)
    d.text((120, 520), sub, font=F(FR, 50), fill=WHITE)
    im.save(path)

def still(img, secs, out):
    subprocess.run([FF, "-y", "-loglevel", "error", "-loop", "1", "-i", img, "-t", f"{secs:.2f}",
                    "-vf", f"fps={FPS},format=yuv420p", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "20", "-an", out], check=True)

def make_ding(path):
    subprocess.run([FF, "-y", "-loglevel", "error", "-f", "lavfi", "-i", "sine=frequency=1320:duration=0.8",
                    "-af", "afade=t=out:st=0.2:d=0.6,volume=0.5", path], check=True)

def build(spec):
    D = spec["dir"]; os.makedirs(D + "/tmp", exist_ok=True)
    ch, qs = spec["chapter"], spec["questions"]
    total = spec.get("total", len(qs))
    ding = D + "/tmp/ding.wav"; make_ding(ding)
    cd_audio = spec["countdown_audio"]
    cd_len = dur(cd_audio)
    parts = []
    title = D + "/tmp/title.png"; frame_title(spec["title"], f"{ch} · {total} questions · Class 8 CT & AI", title)
    still(title, 3.0, D + "/tmp/title.mp4"); parts.append((D + "/tmp/title.mp4", None))
    for q in qs:
        n = q["n"]; t = f"{D}/tmp/q{n:02d}"
        q_audio, e_audio = q["q_audio"], q["e_audio"]
        ql = dur(q_audio) + 0.6; el = dur(e_audio) + 0.6
        # frames
        frame_question(q, n, total, ch, path=t + "_q.png")
        for c in range(5, 0, -1):
            frame_question(q, n, total, ch, countdown=c, path=f"{t}_c{c}.png")
        frame_question(q, n, total, ch, highlight=q["answer"], path=t + "_a.png")
        frame_explain(q, n, total, ch, t + "_e.png")
        frame_key(q, n, total, ch, t + "_k.png")
        # video segments
        segs = []
        still(t + "_q.png", ql, t + "_s1.mp4"); segs.append(t + "_s1.mp4")
        for c in range(5, 0, -1):
            still(f"{t}_c{c}.png", 1.0, f"{t}_cs{c}.mp4"); segs.append(f"{t}_cs{c}.mp4")
        still(t + "_a.png", 2.0, t + "_s3.mp4"); segs.append(t + "_s3.mp4")
        still(t + "_e.png", el, t + "_s4.mp4"); segs.append(t + "_s4.mp4")
        still(t + "_k.png", 4.0, t + "_s5.mp4"); segs.append(t + "_s5.mp4")
        # video-only concat for this question
        with open(t + "_list.txt", "w") as fh:
            for s in segs: fh.write(f"file '{os.path.abspath(s)}'\n")
        vid = t + "_v.mp4"
        subprocess.run([FF, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", t + "_list.txt",
                        "-c", "copy", vid], check=True)
        total_q = ql + 5.0 + 2.0 + el + 4.0
        # audio timeline inside this question
        t_q = 0.0; t_cd = ql; t_ding = ql + 5.0; t_exp = t_ding + 2.0
        ms = lambda x: int(x * 1000)
        bgm = t + "_bgm.wav"
        subprocess.run([FF, "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"sine=frequency=220:duration={total_q:.2f}",
                        "-f", "lavfi", "-i", f"sine=frequency=277:duration={total_q:.2f}",
                        "-filter_complex", "[0][1]amix=inputs=2,volume=0.03", bgm], check=True)
        mixed = t + "_aud.m4a"
        subprocess.run([FF, "-y", "-loglevel", "error",
            "-i", vid, "-i", q_audio, "-i", cd_audio, "-i", ding, "-i", e_audio, "-i", bgm,
            "-filter_complex",
            f"[1]adelay={ms(t_q)}|{ms(t_q)}[a1];"
            f"[2]adelay={ms(t_cd)}|{ms(t_cd)}[a2];"
            f"[3]adelay={ms(t_ding)}|{ms(t_ding)},volume=0.6[a3];"
            f"[4]adelay={ms(t_exp)}|{ms(t_exp)}[a4];"
            f"[5]volume=0.5[a5];"
            f"[a1][a2][a3][a4][a5]amix=inputs=5:normalize=0,atrim=0:{total_q:.2f}[aout]",
            "-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", t + "_full.mp4"], check=True)
        parts.append((t + "_full.mp4", None))
    outro = D + "/tmp/outro.png"; frame_title("Chapter complete!", f"Like · Subscribe · {ch}", outro)
    still(outro, 3.0, D + "/tmp/outro.mp4"); parts.append((D + "/tmp/outro.mp4", None))
    # normalize every part to the same codec/audio params, then concat
    norm = []
    for i, (p, _) in enumerate(parts):
        o = f"{D}/tmp/norm{i:03d}.mp4"
        if p.endswith("title.mp4") or p.endswith("outro.mp4"):
            subprocess.run([FF, "-y", "-loglevel", "error", "-i", p, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                            "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", o], check=True)
        else:
            subprocess.run([FF, "-y", "-loglevel", "error", "-i", p, "-c:v", "libx264", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-ar", "44100", "-ac", "2", "-b:a", "160k", o], check=True)
        norm.append(o)
    with open(D + "/tmp/final_list.txt", "w") as fh:
        for o in norm: fh.write(f"file '{os.path.abspath(o)}'\n")
    out = spec["out"]
    subprocess.run([FF, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", D + "/tmp/final_list.txt",
                    "-c", "copy", out], check=True)
    print("wrote", out, round(dur(out), 1), "s")

if __name__ == "__main__":
    build(json.load(open(sys.argv[1])))
