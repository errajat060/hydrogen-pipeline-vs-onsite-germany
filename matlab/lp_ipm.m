function [x, fval, iter] = lp_ipm(c, A, b)
% Linear program  min c'x  subject to  A x = b, x >= 0,  solved without any toolbox.
% Primal-dual interior point method with Mehrotra's predictor and corrector (S. Mehrotra, 1992, doi:10.1137/0802028).
c = full(c(:)); b = full(b(:));
r = 1./max(sqrt(sum(A.^2, 2)), eps); A = spdiags(r, 0, numel(r), numel(r))*A; b = full(r).*b;     % scale the rows
q = full(1./max(sqrt(sum(A.^2, 1))', eps)); A = A*spdiags(q, 0, numel(q), numel(q)); c = q.*c;    % and the columns
sb = max(1, norm(b, inf)); sc = max(1, norm(c, inf)); b = b/sb; c = c/sc;
[m, n] = size(A); x = ones(n, 1); y = zeros(m, 1); z = ones(n, 1); reg = 1e-11;
for iter = 1:300
    rp = b - A*x; rd = c - A'*y - z; mu = x'*z/n; gap = abs(c'*x - b'*y)/(1 + abs(c'*x));
    if norm(rp, inf) < 1e-8 && norm(rd, inf) < 1e-8 && gap < 1e-9, break, end
    K = decomposition([spdiags(-z./x - reg, 0, n, n), A'; A, reg*speye(m)], 'ldl', 'upper', 'CheckCondition', false);
    [dx, ~, dz] = step(x.*z);                                       % predictor
    ap = len(x, dx); ad = len(z, dz); s = ((x + ap*dx)'*(z + ad*dz)/n/mu)^3;
    [dx, dy, dz] = step(x.*z + dx.*dz - s*mu);                      % corrector
    ap = min(1, 0.995*len(x, dx)); ad = min(1, 0.995*len(z, dz));
    x = x + ap*dx; y = y + ad*dy; z = z + ad*dz;
end
assert(iter < 300, 'lp_ipm: no convergence'); fval = c'*x*sb*sc; x = q.*x*sb;
    function [dx, dy, dz] = step(g)
        u = K\[rd + g./x; rp]; dx = u(1:n); dy = u(n+1:end); dz = -(g + z.*dx)./x;
    end
    function a = len(v, dv), k = dv < 0; a = min([1/0.995; -v(k)./dv(k)]); end
end
