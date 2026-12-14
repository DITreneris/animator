"""Frames this version may change against its baseline, and motion spikes that are not cuts but intended."""
import json
from pathlib import Path
ROOT=Path(__file__).parent
V=json.loads((ROOT/'data/version.json').read_text(encoding='utf-8'))
def frames(spans):return [f for a,b,*_ in spans for f in range(a,b+1)]
CHANGED=frames(V['changed_from_baseline'])
DECLARED=frames(V['declared_motion'])
S5_CHANGED=frames(V['s5_changed'])
BASELINE=[line.split()[0] for line in (ROOT/V['baseline_sources']).read_text(encoding='utf-8').splitlines()]
