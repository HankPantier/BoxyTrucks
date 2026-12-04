# Builds "What I'd buy #2: Land Cruiser" (Dec 4, 2026) from licensed site photos (Wahiba Sands 100 Series, Andries Oudshoorn CC BY-SA 2.0; LX 470 water splash, Pareekshith Indeever / Pexels).
# Hank (Dec 3): "if i were buying a land cruiser today, it would 100% be the 100 series ... it comes down to the engine - that V8 is near indestructable."
# Usage: VOICE=<en_US-joe-medium.onnx> python3 social/hank/fall-drive/build.py <clips dir> <out.mp4>
# Voice B (Hank's pick), conversational; facts only from data/g-class.json and Hank's own statements.
import os, subprocess, sys, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter
CLIPS, OUT = sys.argv[1], sys.argv[2]
WORK = os.environ.get('WORK', '/tmp/whatidbuy2'); os.makedirs(WORK, exist_ok=True)
VOICE = os.environ['VOICE']; W, H = 1080, 1920
F = '/usr/share/fonts/opentype/inter/'
f_title = ImageFont.truetype(F + 'InterDisplay-Bold.otf', 84); f_eye = ImageFont.truetype(F + 'Inter-SemiBold.otf', 30)
f_brand = ImageFont.truetype(F + 'Inter-Bold.otf', 30); f_big = ImageFont.truetype(F + 'InterDisplay-Bold.otf', 104); f_body = ImageFont.truetype(F + 'Inter-Medium.otf', 44)
BRASS = (201, 168, 106)
IMG = 'site/img/'
SEG = [  # kind, src, start, len, eyebrow, title, voice
 ('photo', 'land-cruiser/lc100-wahiba-sands.jpg', 0, 0, "WHAT I'D BUY · #2", 'Land Cruiser',
  "If Hank were buying a Land Cruiser today? A 100 Series. One hundred percent."),
 ('photo', 'lexus/lx470-water-splash.jpg', 0, 0, 'WHY THE 100', 'It comes down to the engine',
  "His reason: it comes down to the engine. The 100's four point seven liter V8 is, in his words, near indestructible. The Lexus L X 470 is the same truck underneath."),
 ('photo', 'land-cruiser/lc100-wahiba-sands.jpg', 0, 0, 'THE SWEET SPOT', '2003–2006',
  "Owners most often point buyers to 2003 and later, when the five-speed automatic arrived."),
 ('photo', 'lexus/lx470-water-splash.jpg', 0, 0, 'BUDGET FOR', 'The timing belt',
  "That V8 runs a timing belt. Owners treat the 90,000-mile belt and water pump service as essential. No receipt? Assume it's due."),
]
END_VOICE = "Every Land Cruiser year, and the ones to avoid, is on boxy trucks dot com. What would you buy?"
def run(c): subprocess.run(c, check=True, capture_output=True)
def tts(text, path):
    subprocess.run(['python3', '-m', 'piper', '-m', VOICE, '--length-scale', '1.0', '--noise-scale', '0.8', '--noise-w-scale', '1.0', '-f', path], input=text.encode(), check=True, capture_output=True)
    with wave.open(path) as w: return w.getnframes() / w.getframerate()
def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    return lines + [cur]
def mark(d, x, y):
    d.rectangle([x, y, x + 34, y + 34], outline=BRASS, width=3); d.rectangle([x, y + 17, x + 34, y + 19], fill=BRASS)
    d.text((x + 48, y + 1), 'BOXY TRUCKS', font=f_brand, fill=(247, 244, 238))
CREDIT = {'land-cruiser/lc100-wahiba-sands.jpg': 'Photo: Andries Oudshoorn · CC BY-SA 2.0', 'lexus/lx470-water-splash.jpg': 'Photo: Pareekshith Indeever / Pexels'}
def overlay(eye, title, path, credit=''):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    g = Image.new('L', (1, H)); [g.putpixel((0, y), int(max(0, (y - 1150) / 770) ** 1.2 * 235)) for y in range(H)]
    im.paste(Image.new('RGBA', (W, H), (14, 15, 14, 255)), (0, 0), g.resize((W, H)))
    top = Image.new('L', (1, H)); [top.putpixel((0, y), int(max(0, (260 - y) / 260) * 150)) for y in range(H)]
    im.paste(Image.new('RGBA', (W, H), (14, 15, 14, 255)), (0, 0), top.resize((W, H)))
    d = ImageDraw.Draw(im); mark(d, 64, 120)
    lines = wrap(d, title, f_title, W - 128); y = 1420 - 92 * (len(lines) - 1)
    d.text((64, y - 58), eye, font=f_eye, fill=BRASS)
    for l in lines: d.text((64, y), l, font=f_title, fill=(247, 244, 238)); y += 92
    if credit: d.text((64, 1600), credit, font=ImageFont.truetype(f_eye.path, 26), fill=(190, 184, 172))
    im.save(path)
def endcard(path):
    bg = Image.open(IMG + 'land-cruiser/lc100-wahiba-sands.jpg').convert('RGB'); s = max(W / bg.width, H / bg.height)
    bg = bg.resize((int(bg.width * s), int(bg.height * s))); l = (bg.width - W) // 2; bg = bg.crop((l, 0, l + W, H)).filter(ImageFilter.GaussianBlur(14))
    bg = Image.blend(bg, Image.new('RGB', (W, H), (14, 15, 14)), 0.7); d = ImageDraw.Draw(bg); mark(d, 64, 120)
    y = 640
    for t in ['What would', 'you buy?']: d.text((64, y), t, font=f_big, fill=(247, 244, 238)); y += 116
    d.text((64, y + 40), "What I'd buy · #2 · Land Cruiser", font=f_eye, fill=BRASS)
    d.text((64, y + 130), 'Every Land Cruiser year, and the ones to avoid:', font=f_body, fill=(217, 211, 198))
    d.text((64, y + 190), 'boxytrucks.com/r/landcruiser', font=f_body, fill=BRASS)
    d.text((64, y + 300), 'Follow for the next one.', font=f_body, fill=(217, 211, 198))
    bg.save(path)
parts, voices, t = [], [], 0.0
def photo_bg(path, out):
    im = Image.open(path).convert('RGB'); s = H / im.height * 1.12
    im = im.resize((int(im.width * s), int(im.height * s))); im.save(out, quality=92); return im.size
for i, (kind, src, ss, ln, eye, title, line) in enumerate(SEG):
    vd = tts(line, f'{WORK}/v{i}.wav'); dur = max(vd + 0.7, ln)
    overlay(eye, title, f'{WORK}/o{i}.png', CREDIT.get(src, ''))
    if kind == 'clip':
        inp = ['-i', f'{CLIPS}/{src}.mov']
        if i == 0:
            base = f"[0:v]trim=start={ss}:duration={ln},setpts=PTS-STARTPTS,split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:2[bg];[b]scale={W}:-2[fg];[bg][fg]overlay=0:(H-h)/2-180"
        else:
            base = f"[0:v]trim=start={ss}:duration={ln},setpts=PTS-STARTPTS,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
        base += f",fps=30,tpad=stop_mode=clone:stop_duration=12,trim=duration={dur:.3f}"
    else:
        pw, ph = photo_bg(IMG + src, f'{WORK}/ph{i}.jpg'); inp = ['-loop', '1', '-i', f'{WORK}/ph{i}.jpg']
        n = int(dur * 30); cx = (pw - W) // 2
        base = f"[0:v]fps=30,trim=duration={dur:.3f},crop={W}:{H}:x='{cx}+({min(cx, 160)})*(n/{n})-{min(cx,160)//2}':y='(ih-{H})/2'"
    vf = base + f"[b2];[b2][1:v]overlay=0:0,format=yuv420p[v]"
    run(['ffmpeg', '-y', '-v', 'error', *inp, '-loop', '1', '-i', f'{WORK}/o{i}.png', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-filter_complex', vf,
         '-map', '[v]', '-map', '2:a', '-t', f'{dur:.3f}', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-r', '30', '-c:a', 'aac', '-b:a', '160k', f'{WORK}/p{i}.mp4'])
    parts.append(f'{WORK}/p{i}.mp4'); voices.append((t + 0.3, f'{WORK}/v{i}.wav')); t += dur
endcard(f'{WORK}/end.png'); ed = tts(END_VOICE, f'{WORK}/vend.wav') + 0.9
run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-i', f'{WORK}/end.png', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-t', f'{ed:.3f}',
     '-vf', 'fps=30,format=yuv420p', '-c:v', 'libx264', '-crf', '20', '-c:a', 'aac', f'{WORK}/pend.mp4'])
parts.append(f'{WORK}/pend.mp4'); voices.append((t + 0.25, f'{WORK}/vend.wav')); t += ed
open(f'{WORK}/list.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{WORK}/list.txt', '-c', 'copy', f'{WORK}/body.mp4'])
ins = ['-i', f'{WORK}/body.mp4']; fl = []
for k, (st, p) in enumerate(voices):
    ins += ['-i', p]; fl.append(f'[{k+1}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int(st*1000)}|{int(st*1000)},volume=1.6[v{k}]')
fl.append('[0:a]' + ''.join(f'[v{k}]' for k in range(len(voices))) + f'amix=inputs={len(voices)+1}:duration=first:normalize=0,alimiter=limit=0.95[a]')
run(['ffmpeg', '-y', '-v', 'error', *ins, '-filter_complex', ';'.join(fl), '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-b:v', '3500k', '-maxrate', '4000k', '-bufsize', '8000k', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', OUT])
print(OUT, f'{t:.1f}s')
