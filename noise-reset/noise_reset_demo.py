import sys, json, numpy as np
from pathsim import Simulation, Connection
from pathsim.blocks import Scope
from pathsim.blocks.noise import WhiteNoise, PinkNoise

#seeded noise: run, sim.reset(), run again -> should repeat the sequence
out = {}
for name, mk in [("WhiteNoise", lambda: WhiteNoise(seed=3, sampling_period=0.05)), ("PinkNoise", lambda: PinkNoise(seed=3, sampling_period=0.05))]:
    blk, sco = mk(), Scope()
    sim = Simulation([blk, sco], [Connection(blk, sco)], dt=0.01, log=False)
    sim.run(1.0); t, a = sco.read(); a = np.ravel(a).copy()
    sim.reset(); sim.run(1.0); _, b = sco.read(); b = np.ravel(b)
    out[name] = {"t": t.tolist(), "run1": a.tolist(), "run2": b.tolist(), "err": float(np.max(np.abs(a - b)))}
json.dump(out, sys.stdout)
