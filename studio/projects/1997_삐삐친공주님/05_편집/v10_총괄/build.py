import subprocess, os, json
A = '../all/'
# (name, src, vin, vout, audio, extra)
# audio: 'native' | ('file', path, ain) | ('src', src, ain)  | 'tone'
# extra: crop (y-zoom), pad (freeze sec)
SEG = [
 ('01_title',  '1535767d', 7.40, 9.40, ('file','thud.wav',0.0), {}),
 ('02_gyhun',  'ef64d343', 0.00, 3.00, ('file','damim_cut.wav',0.0), {'pad':0.65,'gyhun':1}),
 ('03_boys',   'good_chorus', 0.00, 3.60, ('src','7b94a1ff',1.00), {}),
 ('04_yujin_in','good_yujin_ppang', 0.00, 1.60, 'native', {'crop':0.80}),
 ('05_card90', '062fccf3', 0.50, 2.20, 'native', {}),
 ('06_sera_walk','good_chorus', 4.20, 6.20, 'native', {}),
 ('07_boys_bboo','good_chorus', 7.80, 10.00, ('src','good_chorus',7.80), {'alen':2.20}),
 ('08_card0',  'c62a285d', 1.50, 2.20, ('src','good_chorus',10.00), {'afade':0.08}),
 ('09_yujin6', 'good_yujin_ppang', 2.60, 6.30, ('src','good_yujin_ppang',2.60), {'crop':0.80}),
 ('10_sera_cut','good_chorus', 6.00, 7.45, ('src','good_yujin_ppang',6.30), {}),
 ('11_paeA7',  'be30aa61', 0.00, 2.40, 'native', {}),
 ('12_hairtie','f24aa08c', 1.20, 3.90, 'native', {}),
 ('13_paeA9',  'beffb4c5', 0.00, 2.60, 'native', {}),
 ('14_sera_st','7ec824ec', 0.20, 1.50, 'native', {}),
 ('15_yank',   '1395259b', 0.40, 2.40, 'native', {}),
 ('16_bagfall','077d4ed6', 4.05, 5.40, 'native', {}),
 ('17_hanky',  '1535767d', 2.20, 10.00, 'native', {}),
 ('18_balchi', '73979891', 1.80, 5.00, 'native', {}),
 ('19_mwo',    'good_mwo', 0.50, 3.20, 'native', {'crop':0.80}),
 ('20_oppas',  '0832d778', 0.00, 4.40, 'native', {}),
 ('21_sera_gl','cc209504', 0.15, 0.75, 'tone', {}),
 ('22_taeo_oppa','bdd9e654', 0.00, 2.90, 'native', {}),
 ('23_taeo',   '76aa88e2', 1.60, 3.00, 'native', {}),
 ('24_end',    '6f09f846', 2.40, 5.04, 'native', {'pad':1.2}),
]
os.makedirs('seg', exist_ok=True)
lst = []
t = 0.0
times = {}
for name, src, vi, vo, au, ex in SEG:
    d = vo - vi
    pad = ex.get('pad', 0)
    D = d + pad
    vf = [f"trim={vi}:{vo}", "setpts=PTS-STARTPTS"]
    z = ex.get('crop')
    if z:
        vf.append(f"crop=iw*{z}:ih*{z}:(iw-iw*{z})/2:0")
    vf += ["scale=480:854", "fps=24", "setsar=1"]
    if pad:
        vf.append(f"tpad=stop_mode=clone:stop_duration={pad}")
    if ex.get('gyhun'):
        font = '/root/.fonts/NotoSansKR-900.ttf'
        for i, line in enumerate(['10분 더 공부하면', '미래의 아내 얼굴이', '바뀐다']):
            vf.append(f"drawtext=fontfile={font}:text='{line}':fontcolor=0x2a1a10:fontsize=26:x=(w-tw)/2:y=330+{i}*44")
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', A + src + '.mp4']
    if au == 'native':
        af = f"[0:a]atrim={vi}:{vo},asetpts=PTS-STARTPTS"
    elif au == 'tone':
        cmd += ['-i', 'tone.wav']; af = f"[1:a]atrim=0:{D},asetpts=PTS-STARTPTS,volume=0.6"
    elif au[0] == 'file':
        cmd += ['-i', au[1]]; af = f"[1:a]atrim={au[2]}:{au[2]+D},asetpts=PTS-STARTPTS"
    else:
        cmd += ['-i', A + au[1] + '.mp4']; al = ex.get('alen', D)
        af = f"[1:a]atrim={au[2]}:{au[2]+al},asetpts=PTS-STARTPTS"
    af += f",aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,apad=whole_dur={D},atrim=0:{D}"
    fd = ex.get('afade', 0.012)
    af += f",afade=t=in:d=0.012,afade=t=out:st={max(0, D - fd)}:d={fd}[a]"
    fc = f"[0:v]{','.join(vf)}[v];{af}"
    out = f"seg/{name}.mp4"
    subprocess.run(cmd + ['-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-t', f"{D}",
                    '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                    '-c:a', 'pcm_s16le', out], check=True)
    times[name] = (round(t, 3), round(t + D, 3))
    t += D
    lst.append(f"file '{out}'")
open('list.txt', 'w').write('\n'.join(lst) + '\n')
json.dump(times, open('times.json', 'w'), ensure_ascii=False, indent=0)
print(round(t, 2)); print(times)
