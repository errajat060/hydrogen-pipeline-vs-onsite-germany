% Whole investment model written and solved in MATLAB with the own solver lp_ipm.m (73 five-day blocks, as in GAMS).
% Question: how much more expensive could the pipeline be before on-site production wins?
here = fileparts(mfilename('fullpath')); w = readtable(fullfile(here, '..', 'gams', 'profiles_small.csv')); n = height(w);
ann = @(inv,fom,life) inv*(0.07/(1 - 1.07^-life) + fom); dt = 120; D = 100; eta = 0.6217; eb = 0.96;
k = [ann(1383300,.012167,30) ann(482500,.024757,40) ann(1886000,.04,25) ann(213900,.003375,10) ann(189900,0,25)];
kp = ann(381.8331,.031667,50)*500;
% Operation per region: e, ch, dis, soc, h (N then S), then the flow. Capacities: wind, pv, el, bat power, bat energy, store.
I = speye(n); O = sparse(n, n); L = I - I(:, [2:n 1])';                % L*h = change of the storage level, year is a cycle
v = @(z,j) (z - 1)*5 + j; nb = 11; blk = @(list) cell2mat_sparse(list, n, nb);
Aub = []; Cub = [];
for z = 1:2
    if z == 1, W = w.wN; Q = w.sN; else, W = w.wS; Q = w.sS; end
    Aub = [Aub; blk({v(z,1), I; v(z,2), I; v(z,3), -I})]; C = sparse(n, 13); C(:, (z-1)*6 + 1) = -W; C(:, (z-1)*6 + 2) = -Q; Cub = [Cub; C]; %#ok<AGROW>
    cap = [3 4 4 5 6];                                                  % which capacity limits e, ch, dis, soc, h
    for j = 1:5, Aub = [Aub; blk({v(z,j), I})]; C = sparse(n, 13); C(:, (z-1)*6 + cap(j)) = -1; Cub = [Cub; C]; end %#ok<AGROW>
end
Aub = [Aub; blk({11, I})]; C = sparse(n, 13); C(:, 13) = -1; Cub = [Cub; C];
Aeq = [blk({v(1,4), L; v(1,2), -eb*dt*I; v(1,3), dt/eb*I}); blk({v(2,4), L; v(2,2), -eb*dt*I; v(2,3), dt/eb*I}); ...
       blk({v(1,5), L; v(1,1), -eta*dt*I; 11, dt*I}); blk({v(2,5), L; v(2,1), -eta*dt*I; 11, -dt*I})];
beq = [zeros(3*n, 1); -D*dt*ones(n, 1)]; mu = size(Aub, 1);
A = [Aub Cub speye(mu); Aeq sparse(4*n, 13 + mu)]; b = [zeros(mu, 1); beq];
cost = @(f) [zeros(nb*n, 1); k'; ann(2674,0,100); k'; ann(16974,.02,20); f*kp; zeros(mu, 1)];
factor = [1; 5; 10; 20; 40]; lcoh = zeros(5, 1); iterations = zeros(5, 1);
for j = 1:5
    [~, fval, iterations(j)] = lp_ipm(cost(factor(j)), A, b); lcoh(j) = fval/(D*8760)*0.0333216;
end
keep = [1:10*n, 11*n+1:11*n+12, 11*n+14:size(A, 2)]; c0 = cost(1);      % no pipeline: remove flow and pipe
[~, f0] = lp_ipm(c0(keep), A(:, keep), b); onsite = repmat(f0/(D*8760)*0.0333216, 5, 1);
tab = table(factor, lcoh, onsite, iterations); disp(tab); writetable(tab, fullfile(here, '..', 'results', 'matlab_pipe_cost.csv'));
f = figure('Color', 'w', 'Position', [100 100 760 420]); plot(factor, lcoh, 'o-', factor, onsite, '--', 'LineWidth', 1.6); grid on
xlabel('Pipeline cost, multiple of the base case'); ylabel('Hydrogen cost, EUR/kg'); legend('Best plan with a pipeline allowed', 'On site only', 'Location', 'southeast')
title('How expensive may the pipeline be? (MATLAB, own LP solver)'); ylim([4 9.5]); exportgraphics(f, fullfile(here, '..', 'figures', 'matlab_pipe_cost.png'), 'Resolution', 160);
function M = cell2mat_sparse(list, n, nb)                              % puts n by n blocks into one block row
M = sparse(n, nb*n); for q = 1:size(list, 1), M(:, (list{q,1}-1)*n + (1:n)) = list{q,2}; end
end
