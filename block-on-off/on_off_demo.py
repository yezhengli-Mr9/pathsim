import sys, json
import numpy as np
from pathsim import Simulation, Connection
from pathsim.blocks import Source, Constant, Amplifier, Adder, Scope
from pathsim.events import Schedule

def amp_case():
    src = Source(lambda t: t); amp = Amplifier(2.0); amp.off(); sco = Scope()
    sim = Simulation([src, amp, sco], [Connection(src, amp), Connection(amp, sco[0]), Connection(src, sco[1])],
        events=[Schedule(t_start=0.5, t_period=10, func_act=lambda t: amp.on())], dt=0.1, log=False)
    sim.run(1.0)
    t, (y, u) = sco.read()
    return t.tolist(), y.tolist(), u.tolist()

def loop_case():
    c = Constant(1.0); add = Adder(); amp = Amplifier(1.0); amp.off(); half = Amplifier(0.5); sco = Scope()
    sim = Simulation([c, add, amp, half, sco], [Connection(c, add[0]), Connection(add, amp), Connection(amp, half, sco), Connection(half, add[1])],
        events=[Schedule(t_start=0.5, t_period=10, func_act=lambda t: amp.on())], dt=0.1, log=False)
    sim.run(1.0)
    t, y = sco.read()
    return t.tolist(), np.ravel(y).tolist()

print(json.dumps({"amp": amp_case(), "loop": loop_case()}))
