import os, sys, json, tempfile, numpy as np
from pathsim import Simulation, Connection
from pathsim.blocks import Source, Scope
from pathsim.blocks.discrete import DiscreteStateSpace, DiscreteIntegrator, FirstOrderHold, DiscreteDerivative, DiscreteTransferFunction, TappedDelay

#run 0..2 s uninterrupted vs. save at 1 s, load into a fresh model, continue to 2 s
cases = {
    "DiscreteStateSpace": lambda: DiscreteStateSpace(A=[[0.9]], B=[[1.0]], C=[[1.0]], T=0.1),
    "DiscreteIntegrator": lambda: DiscreteIntegrator(T=0.1),
    "FirstOrderHold": lambda: FirstOrderHold(T=0.1),
    "DiscreteDerivative": lambda: DiscreteDerivative(T=0.1),
    "DiscreteTransferFunction": lambda: DiscreteTransferFunction(Num=[1.0], Den=[1.0, -0.5], T=0.1),
    "TappedDelay": lambda: TappedDelay(N=3, T=0.1),
}
out = {}
for name, mk in cases.items():
    def build():
        src, blk, sco = Source(lambda t: np.sin(3*t) + t), mk(), Scope()
        conns = [Connection(src, blk)] + [Connection(blk[i], sco[i]) for i in range(len(blk.outputs))]
        return Simulation([src, blk, sco], conns, dt=0.01, log=False), sco
    a, sa = build(); a.run(1.0)
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "cp"); a.save_checkpoint(p); a.run(1.0)
        b, sb = build(); b.load_checkpoint(p); b.run(1.0)
    ta, da = sa.read(); tb, db = sb.read()
    out[name] = {"t": ta.tolist(), "ref": np.atleast_2d(da)[-1].tolist(), "cont": np.atleast_2d(db)[-1].tolist(),
                 "err": float(np.max(np.abs(np.atleast_2d(da) - np.atleast_2d(db))))}
json.dump(out, sys.stdout)
