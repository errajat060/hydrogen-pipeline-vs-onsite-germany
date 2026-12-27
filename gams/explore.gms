$title How expensive may the pipeline be before on-site production wins? (LP, 5-day means)
$offdigit
$eolcom #
sets t / t1*t73 /, r / N, S /, c / wind, pv, el, batp, bate, sto /;
table cf(t,*) availability
$ondelim
$include profiles_small.csv
$offdelim
;
scalars dt /120/, D /100/, eta /0.6217/, eb /0.96/, km /500/, i /0.07/;
$macro ann(inv,fom,n) (inv*(i/(1-(1+i)**(-(n)))+fom))
parameter k(r,c); 
k(r,'wind') = ann(1383300,0.012167,30); k(r,'pv') = ann(482500,0.024757,40); k(r,'el') = ann(1886000,0.04,25);
k(r,'batp') = ann(213900,0.003375,10); k(r,'bate') = ann(189900,0,25); k('N','sto') = ann(2674,0,100); k('S','sto') = ann(16974,0.02,20);
scalar fac cost multiple /1/; scalar kp; kp = ann(381.8331,0.031667,50)*km;
parameter wi(r,t), so(r,t); wi('N',t) = cf(t,'wN'); so('N',t) = cf(t,'sN'); wi('S',t) = cf(t,'wS'); so('S',t) = cf(t,'sS');
positive variables x(r,c), pipe, e(r,t), ch(r,t), dis(r,t), soc(r,t), h(r,t), f(t); variable z;
equations pow(r,t), ce(r,t), cc(r,t), cd(r,t), cs(r,t), ch2(r,t), cf2(t), bs(r,t), hn(t), hs(t), obj;
pow(r,t).. e(r,t) + ch(r,t) - dis(r,t) =l= wi(r,t)*x(r,'wind') + so(r,t)*x(r,'pv');
ce(r,t)..  e(r,t) =l= x(r,'el');
cc(r,t)..  ch(r,t) =l= x(r,'batp');
cd(r,t)..  dis(r,t) =l= x(r,'batp');
cs(r,t)..  soc(r,t) =l= x(r,'bate');
ch2(r,t).. h(r,t) =l= x(r,'sto');
cf2(t)..   f(t) =l= pipe;
bs(r,t)..  soc(r,t) =e= soc(r,t--1) + dt*(eb*ch(r,t) - dis(r,t)/eb);
hn(t)..    h('N',t) =e= h('N',t--1) + dt*(eta*e('N',t) - f(t));
hs(t)..    h('S',t) =e= h('S',t--1) + dt*(eta*e('S',t) + f(t) - D);
obj..      z =e= sum((r,c), k(r,c)*x(r,c)) + fac*kp*pipe;
model net / all /;
set j / 1*5 /; parameter ff(j) / 1 1, 2 5, 3 10, 4 20, 5 40 /;
file out / '../results/gams_pipe_cost.csv' /; put out; out.nd = 6; put 'factor,lcoh,pipe_MW' /;
loop(j, fac = ff(j); solve net using lp minimizing z; abort$(net.modelstat > 1) 'no optimum found';
  put fac:0:0 ',' (z.l/(D*8760)*0.0333216):0:6 ',' pipe.l:0:4 /; );
putclose;
