import sys, json, numpy as np
from pathsim import Simulation, Connection
from pathsim.blocks import Switch, Source, Constant, Amplifier, Adder, Scope
from pathsim.events import Schedule
#1) switch selected by an event at t=0.5 s, input u(t)=t
src = Source(lambda t: t); amp = Amplifier(1.0); sw = Switch(); sc = Scope()
ev = Schedule(t_start=0.5, t_period=100, func_act=lambda t: sw.select(0))
sim = Simulation([sw, sc, amp, src], [Connection(src, amp), Connection(amp, sw), Connection(sw, sc)], events=[ev], dt=0.1, log=False)
sim.run(1.0); t, y = sc.read()
#2) loop y = 1 + 0.5 y closed by the switch, exact y = 2
C = Constant(1.0); add = Adder(); A = Amplifier(0.5); S = Switch(); sc2 = Scope()
sim2 = Simulation([S, A, add, C, sc2], [Connection(C, add[0]), Connection(add, S, sc2), Connection(S, A), Connection(A, add[1])], dt=0.1, log=False)
sim2.run(0.2); S.select(0); sim2.run(0.6); t2, y2 = sc2.read()
json.dump({"t": t.tolist(), "y": y[0].tolist(), "t2": t2.tolist(), "y2": y2[0].tolist()}, open(sys.argv[1], "w"))
print(sys.argv[1], "lag max %.3f" % np.max(np.abs(y[0][t > 0.55] - t[t > 0.55])), "loop values", np.round(y2[0], 4))
