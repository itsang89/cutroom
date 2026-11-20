# python3 sheet.py out.png img1 img2 ...  -> 6-wide grid of stills (preview only)
import subprocess, sys
out, files = sys.argv[1], sys.argv[2:]
n = len(files); cols = 6; w, h = 300, 533
f = ''.join(f'[{i}]scale={w}:{h}[v{i}];' for i in range(n)) + ''.join(f'[v{i}]' for i in range(n))
f += f"xstack=inputs={n}:layout=" + '|'.join(f'{(i%cols)*w}_{(i//cols)*h}' for i in range(n)) + ':fill=black'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *sum((['-i', x] for x in files), []), '-filter_complex', f, '-frames:v', '1', out], check=True)
