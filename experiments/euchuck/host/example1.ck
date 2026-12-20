0 => int id;
adc => LPF filtL => DelayL echoL => Gain levelL => dac;
32::ms => echoL.max;
(2+(id%11))::ms => echoL.delay;
while (Panel.active) {
(700+1800*Panel.a+200*Panel.d) => filtL.freq;
(0.9+0.2*Panel.b+0.1*Panel.e) => filtL.Q;
(0.2+0.4*Panel.c+0.1*Panel.f) => levelL.gain;
1::ms => now;
}
