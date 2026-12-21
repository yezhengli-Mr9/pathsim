function thermo_ref(outfile)
mdl = 'thermoref'; new_system(mdl);
add_block('simulink/Continuous/Integrator',[mdl '/T'],'InitialCondition','25');
add_block('simulink/Discontinuities/Relay',[mdl '/R'],'OnSwitchValue','21','OffSwitchValue','19','OnOutputValue','0','OffOutputValue','1');
add_block('simulink/Math Operations/Gain',[mdl '/Heat'],'Gain','2');
add_block('simulink/Math Operations/Gain',[mdl '/Loss'],'Gain','-0.1');
add_block('simulink/Sources/Constant',[mdl '/Amb'],'Value','1');
add_block('simulink/Math Operations/Sum',[mdl '/Add'],'Inputs','+++');
add_block('simulink/Sinks/Out1',[mdl '/Y1']); add_block('simulink/Sinks/Out1',[mdl '/Y2']);
add_line(mdl,'T/1','R/1'); add_line(mdl,'T/1','Loss/1'); add_line(mdl,'T/1','Y1/1');
add_line(mdl,'R/1','Heat/1'); add_line(mdl,'R/1','Y2/1');
add_line(mdl,'Heat/1','Add/1'); add_line(mdl,'Loss/1','Add/2'); add_line(mdl,'Amb/1','Add/3'); add_line(mdl,'Add/1','T/1');
set_param(mdl,'StopTime','60','Solver','ode45','MaxStep','0.01','SaveOutput','on','OutputSaveName','yout','SaveFormat','Array','SaveTime','on','TimeSaveName','tout');
out = sim(mdl); t = out.tout; y = out.yout;
writematrix([t y], outfile);
fprintf('Simulink: T(60)=%.3f heater(0)=%g Tmax=%.2f Tmin(t>10)=%.2f\n', y(end,1), y(1,2), max(y(:,1)), min(y(t>10,1)));
close_system(mdl,0);
end
