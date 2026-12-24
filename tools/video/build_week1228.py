import subprocess, os, sys
W = "/home/claude/w1228"; P = W + "/png/"; S = W + "/seg/"; OUT = W + "/out/"
os.makedirs(S, exist_ok=True); os.makedirs(OUT, exist_ok=True)
FER = "/home/claude/ccowebsite/artifacts/hco-homes/public/listings/sunbeam-woods-jacksonville/"

def sh(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)

ENC = "-c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -an"

def clip(name, src, ss, t, ov=None, fin=0.3, fout=None, fps=24):
    vf = f"[0:v]scale=1080:1920:flags=lanczos,setsar=1,fps={fps},format=yuv420p[v]"
    if ov:
        fo = fout if fout is not None else t - 0.9
        vf += f";[1:v]format=rgba,fade=in:st={fin}:d=0.5:alpha=1,fade=out:st={fo}:d=0.5:alpha=1[o];[v][o]overlay=0:0:shortest=1,format=yuv420p[v2]"
        sh(f'ffmpeg -v error -y -ss {ss} -t {t} -i {src} -loop 1 -t {t} -i {ov} -filter_complex "{vf}" -map "[v2]" {ENC} -r {fps} {S}{name}.mp4')
    else:
        sh(f'ffmpeg -v error -y -ss {ss} -t {t} -i {src} -filter_complex "{vf}" -map "[v]" {ENC} -r {fps} {S}{name}.mp4')

def still(name, png, t, fps, z=0.025):
    n = int(t * fps)
    vf = f"scale=2160:3840,zoompan=z='1+{z}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps={fps},setsar=1,format=yuv420p"
    sh(f'ffmpeg -v error -y -loop 1 -i {png} -frames:v {n} -vf "{vf}" {ENC} -r {fps} {S}{name}.mp4')

def half(src, t, fps, out, z0=1.0, z1=1.07):
    n = int(t * fps)
    vf = (f"scale=2160:1920:force_original_aspect_ratio=increase,crop=2160:1920,"
          f"zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x960:fps={fps},setsar=1")
    sh(f'ffmpeg -v error -y -loop 1 -i {src} -frames:v {n} -vf "{vf}" {ENC} {out}')

def split(name, top, bot, ov, t, fps=30):
    half(top, t, fps, S + name + "_t.mp4", 1.0, 1.07)
    half(bot, t, fps, S + name + "_b.mp4", 1.07, 1.0)
    fc = (f"[0:v][1:v]vstack=2,drawbox=x=0:y=957:w=1080:h=6:color=0xF2EEE5:t=fill[v];"
          f"[2:v]format=rgba,fade=in:st=0.3:d=0.5:alpha=1,fade=out:st={t-0.9}:d=0.5:alpha=1[o];[v][o]overlay=0:0:shortest=1,format=yuv420p[v2]")
    sh(f'ffmpeg -v error -y -i {S}{name}_t.mp4 -i {S}{name}_b.mp4 -loop 1 -t {t} -i {ov} -filter_complex "{fc}" -map "[v2]" {ENC} -r {fps} {S}{name}.mp4')

def chain(segs, durs, out, xd=0.8, fps=30, xds=None):
    xds = xds or [xd] * (len(segs) - 1)
    ins = " ".join(f"-i {S}{s}.mp4" for s in segs)
    fc = []; prev = "[0:v]"; off = 0
    for i in range(1, len(segs)):
        xd = xds[i - 1]; off += durs[i - 1] - xd
        lab = f"[x{i}]"
        fc.append(f"{prev}[{i}:v]xfade=transition=fade:duration={xd}:offset={off:.3f}{lab}")
        prev = lab
    fc.append(f"{prev}format=yuv420p[vo]")
    sh(f'ffmpeg -v error -y {ins} -filter_complex "{";".join(fc)}" -map "[vo]" {ENC} -r {fps} -movflags +faststart {OUT}{out}')

which = sys.argv[1:] or ["a", "g", "d"]
if "a" in which:
    clip("a1", W + "/broll/86614.mov", 0.9, 5.2, P + "a-hook.png", fin=0.15, fout=4.3)
    clip("a2", W + "/broll/91237.mov", 0.3, 4.8, P + "a-fact.png", fin=0.8, fout=3.9)
    still("a3", P + "a-tension.png", 2.8, 24, 0.02)
    still("a4", P + "a-payoff.png", 5.6, 24, 0.02)
    still("ab", P + "cream.png", 1.0, 24, 0.0)
    chain(["a1", "a2", "a3", "ab", "a4"], [5.2, 4.8, 2.8, 1.0, 5.6], "cco-january-buyers-a.mp4", fps=24, xds=[0.8, 0.8, 0.5, 0.5])
if "g" in which:
    split("g1", FER + "01-exterior-front.jpg", W + "/src/ash1.jpg", P + "g-lab1.png", 4.6)
    split("g2", FER + "14-kitchen.jpg", W + "/src/ash2.jpg", P + "g-lab2.png", 4.6)
    still("g3", P + "g-nums.png", 4.2, 30, 0.015)
    still("g4", P + "g-end.png", 4.2, 30, 0.02)
    still("gb", P + "cream.png", 1.0, 30, 0.0)
    chain(["g1", "g2", "g3", "gb", "g4"], [4.6, 4.6, 4.2, 1.0, 4.2], "cco-same-3-beds-g.mp4", xds=[0.8, 0.8, 0.5, 0.5])
if "d" in which:
    segs = []; durs = []; xds = []
    still("db", P + "cream-frame.png", 0.9, 30, 0.0)
    for i in range(1, 8):
        still(f"d{i}", P + f"duval26v-{i}.png", 3.0, 30, 0.012); segs.append(f"d{i}"); durs.append(3.0)
        if i < 7: segs.append("db"); durs.append(0.9)
    chain(segs, durs, "cco-duval-2026-numbers-d.mp4", xds=[0.4] * (len(segs) - 1))
print("ok")
