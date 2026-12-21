import os, sys, json, tempfile, numpy as np
from pathsim import Simulation, Connection
from pathsim.blocks import Scope
from pathsim.blocks.sources import PulseSource

#run 0..2 s uninterrupted vs. save at 1 s (mid rising edge), load into a fresh model, continue
def build():
    src, sco = PulseSource(T=0.8, t_rise=0.2, t_fall=0.2, duty=0.25, tau=0.1), Scope()
    return Simulation([src, sco], [Connection(src, sco)], dt=0.01, log=False), sco
a, sa = build(); a.run(1.0)
with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "cp"); a.save_checkpoint(p); a.run(1.0)
    b, sb = build(); b.load_checkpoint(p); b.run(1.0)
ta, da = sa.read(); tb, db = sb.read()
json.dump({"t": ta.tolist(), "ref": np.ravel(da).tolist(), "cont": np.ravel(db).tolist(),
           "err": float(np.max(np.abs(da - db)))}, sys.stdout)
