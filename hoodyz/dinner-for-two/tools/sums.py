"""Write SHA256SUMS for every git-tracked file in this folder, or check it with --check [--skip qa/].
--skip leaves out a path prefix: run_all.sh checks the sources before a run, since qa/ is rewritten by every run.
Media that stays on the rendering machine (MP4s, mix.wav, the G3b baseline) is listed in MEDIA.sha256 instead."""
import hashlib,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
names=subprocess.check_output(['git','ls-files','-z','.'],cwd=ROOT).decode().split('\0')
lines=[f'{hashlib.sha256((ROOT/n).read_bytes()).hexdigest()}  {n}\n' for n in sorted(names) if n and n!='SHA256SUMS']
if '--check' in sys.argv:
    skip=sys.argv[sys.argv.index('--skip')+1] if '--skip' in sys.argv else None
    keep=lambda l:not skip or not l.split()[1].startswith(skip)
    old=[l for l in (ROOT/'SHA256SUMS').read_text(encoding='utf-8').splitlines(keepends=True) if keep(l)]
    diff=sorted(set(old)^{l for l in lines if keep(l)},key=lambda l:l.split()[1])
    for line in diff:print(('stale ' if line in old else 'now   ')+line,end='')
    print('SHA256SUMS:',len(old),'files'+(f' outside {skip}' if skip else '')+',','OK' if not diff else f'{len(diff)} lines differ')
    sys.exit(1 if diff else 0)
(ROOT/'SHA256SUMS').write_text(''.join(lines),encoding='utf-8')
print(len(lines),'files')
