0 => int id;
adc.left => LPF filtL => DelayL echoL => Gain levelL => dac.left;
32::ms => echoL.max;
(2+(id%11))::ms => echoL.delay;
adc.right => LPF filtR => DelayL echoR => Gain levelR => dac.right;
32::ms => echoR.max;
(2+(id%11))::ms => echoR.delay;
while (Panel.active) {
(700+1800*Panel.a+200*Panel.d) => filtL.freq;
(0.9+0.2*Panel.b+0.1*Panel.e) => filtL.Q;
(0.2+0.4*Panel.c+0.1*Panel.f) => levelL.gain;
(700+1800*Panel.a+200*Panel.d) => filtR.freq;
(0.9+0.2*Panel.b+0.1*Panel.e) => filtR.Q;
(0.2+0.4*Panel.c+0.1*Panel.f) => levelR.gain;
1::ms => now;
}
