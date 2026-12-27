% Independent check of the exported optimum in MATLAB: balances, limits and cost are recomputed from the CSV files.
here = fileparts(mfilename('fullpath')); res = fullfile(here, '..', 'results');
ann = @(inv,fom,n) inv*(0.07/(1 - 1.07^-n) + fom);
c = [ann(1383.3e3,.012167,30) ann(482.5e3,.024757,40) ann(1886e3,.04,25) ann(213.9e3,.003375,10) ann(189.9e3,0,25) ann(2674,0,100) ann(16974,.02,20) ann(381.8331,.031667,50)*500];
name = ["pipeline"; "onsite"]; tab = table();
for k = 1:2
    d = readtable(fullfile(res, "dispatch_" + name(k) + ".csv")); s = jsondecode(fileread(fullfile(res, "case_" + name(k) + ".json"))); x = s.caps; dt = 3;
    hN = d.hN - circshift(d.hN, 1) - dt*(0.6217*d.eN - d.flow); hS = d.hS - circshift(d.hS, 1) - dt*(0.6217*d.eS + d.flow - 100);
    pN = d.eN + d.chN - d.disN - x.windN*d.wN - x.pvN*d.sN; pS = d.eS + d.chS - d.disS - x.windS*d.wS - x.pvS*d.sS;
    cost = c([1 2 3 4 5 6])*[x.windN; x.pvN; x.elN; x.batpN; x.bateN; x.stoN] + c([1 2 3 4 5 7])*[x.windS; x.pvS; x.elS; x.batpS; x.bateS; x.stoS] + c(8)*x.pipe;
    lcoh = cost/876000*0.0333216;
    tab = [tab; table(name(k), max(abs([hN; hS])), max([pN; pS]), max([d.eN - x.elN; d.eS - x.elS; d.hN - x.stoN; d.hS - x.stoS; d.flow - x.pipe]), lcoh, s.lcoh, ...
        'VariableNames', {'case_name','h2_balance_error_MWh','power_excess_MW','limit_excess','lcoh_matlab','lcoh_python'})]; %#ok<AGROW>
end
disp(tab); writetable(tab, fullfile(res, 'matlab_check.csv'));
d = readtable(fullfile(res, 'dispatch_pipeline.csv')); f = figure('Color', 'w', 'Position', [100 100 760 420]);
plot((1:height(d))/8, d.hN/1000, 'LineWidth', 1.5); grid on; xlabel('Day of 2025'); ylabel('Hydrogen in cavern, GWh (LHV)'); title('Seasonal storage in the north-east (MATLAB)')
exportgraphics(f, fullfile(here, '..', 'figures', 'matlab_storage.png'), 'Resolution', 160);
