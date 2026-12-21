import sys, numpy as np
from pathsim import Simulation, Connection
from pathsim.blocks import Relay, Integrator, Amplifier, Adder, Constant, Scope
#room: dT/dt = 0.1*(10 - T) + 2*heater, heater on below 19, off above 21, start at 25
T = Integrator(25.0)
th = Relay(threshold_up=21.0, threshold_down=19.0, value_up=0.0, value_down=1.0)
amb = Constant(1.0); loss = Amplifier(-0.1); heat = Amplifier(2.0); add = Adder(); sc = Scope()
sim = Simulation([T, th, amb, loss, heat, add, sc],
    [Connection(T, th, loss, sc[0]), Connection(th, heat, sc[1]), Connection(heat, add[0]),
     Connection(loss, add[1]), Connection(amb, add[2]), Connection(add, T)], dt=0.01, log=False)
sim.run(60)
t, y = sc.read()
np.savetxt(sys.argv[1], np.column_stack([t, y[0], y[1]]), delimiter=",")
print(sys.argv[1], "T(60)=%.3f heater(0)=%g Tmax=%.2f Tmin(t>10)=%.2f" % (y[0][-1], y[1][0], y[0].max(), y[0][t>10].min()))
