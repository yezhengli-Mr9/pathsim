mdl = 'seeded_noise_rerun'; new_system(mdl); 
add_block('simulink/Sources/Random Number', [mdl '/RN'], 'Seed', '3', 'SampleTime', '0.05');
add_block('simulink/Sinks/Out1', [mdl '/Out']); add_line(mdl, 'RN/1', 'Out/1');
set_param(mdl, 'StopTime', '0.5', 'SaveOutput', 'on', 'SaveFormat', 'Array', 'Solver', 'FixedStepDiscrete', 'FixedStep', '0.05');
o1 = sim(mdl); o2 = sim(mdl);
y1 = o1.get('yout'); y2 = o2.get('yout');
fprintf('SIMULINK max|run1-run2| = %g, n=%d\n', max(abs(y1 - y2)), numel(y1));
close_system(mdl, 0);
