import subprocess, os, json
A = '../all/'
# (name, src, vin, vout, audio, extra)
# audio: 'native' | ('file', path, ain) | ('src', src, ain)  | 'tone'
# extra: crop (y-zoom), pad (freeze sec)
SEG = [
 ('01_title',  '1535767d', 7.40, 9.40, ('file','thud.wav',0.0), {}),
 ('02_gyhun',  'ef64d343', 0.00, 3.00, ('file','damim_cut.wav',0.0), {'zoom':1,'gyhun':1,'pad':0.6}),
 ('03_class',  'ef64d343', 3.60, 7.95, ('src','7b94a1ff',0.35), {'under':('ef64d343',3.60,0.25)}),
 ('04_boys',   'good_chorus', 0.00, 3.40, 'native', {}),
 ('05_yujin_in','good_yujin_ppang', 0.00, 1.40, 'native', {'crop':0.80}),
 ('06_card90', '062fccf3', 0.60, 1.70, 'native', {'zoom':1}),
 ('07_sera_walk','good_chorus', 4.20, 6.00, 'native', {}),
 ('08_boys_bboo','good_chorus', 7.80, 10.00, ('src','good_chorus',7.80), {'alen':2.20}),
 ('09_card0',  'c62a285d', 1.50, 2.20, ('src','good_chorus',10.00), {'afade':0.08,'zoom':1}),
 ('10_yujin6', 'good_yujin_ppang', 2.60, 6.30, ('src','good_yujin_ppang',2.60), {'crop':0.80}),
 ('11_sera_cut','good_chorus', 6.00, 7.45, ('src','good_yujin_ppang',6.30), {}),
 ('12_paeA7',  'be30aa61', 0.00, 2.20, 'native', {}),
 ('13_hairtie','f24aa08c', 1.30, 3.70, 'native', {}),
 ('14_paeA9',  'beffb4c5', 0.00, 2.40, 'native', {}),
 ('15_sera_st','7ec824ec', 0.20, 1.30, 'native', {}),
 ('16_yank',   '1395259b', 0.50, 2.20, 'native', {}),
 ('17_bagfall','077d4ed6', 4.05, 5.30, 'native', {}),
 ('18_lift',   '1535767d', 3.00, 4.90, ('src','1535767d',4.00), {'alen':1.90}),
 ('19_stomp',  '1535767d', 6.70, 9.40, ('src','1535767d',5.90), {'alen':2.55,'thud':1}),
 ('20_balchi', '73979891', 2.00, 5.00, 'native', {}),
 ('21_mwo',    'good_mwo', 0.80, 3.20, 'native', {'crop':0.80}),
 ('22_oppas',  '0832d778', 0.00, 4.30, 'native', {}),
 ('23_sera_gl','cc209504', 0.15, 0.75, 'tone', {}),
 ('24_taeo_oppa','bdd9e654', 0.00, 2.80, 'native', {}),
 ('25_taeo',   '76aa88e2', 1.60, 2.90, 'native', {}),
 ('26_end',    '6f09f846', 2.40, 5.04, 'native', {'pad':1.2}),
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
    if ex.get('gyhun'):
        font = '/root/.fonts/NotoSansKR-900.ttf'
        for i, line in enumerate(['10분 더 공부하면', '미래의 아내 얼굴이', '바뀐다']):
            vf.append(f"drawtext=fontfile={font}:text='{line}':fontcolor=0x2a1a10:fontsize=26:x=(w-tw)/2:y=330+{i}*44")
    if pad:
        vf.append(f"tpad=stop_mode=clone:stop_duration={pad}")
    if ex.get('zoom'):
        vf.append(f"zoompan=z='1+0.07*on/({D}*24)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=480x854:fps=24")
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
    if ex.get('under'):
        u=ex['under']; cmd += ['-i', A + u[0] + '.mp4']; n=len([c for c in cmd if c=='-i'])-1
        af += f"[m];[{n}:a]atrim={u[1]}:{u[1]+D},asetpts=PTS-STARTPTS,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,volume={u[2]}[u];[m][u]amix=2:normalize=0"
    if ex.get('thud'):
        cmd += ['-i', 'thud.wav']; n=len([c for c in cmd if c=='-i'])-1
        af += f"[m2];[{n}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,atrim=0:1.2,adelay=150|150,apad=whole_dur={D}[th];[m2][th]amix=2:normalize=0"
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
