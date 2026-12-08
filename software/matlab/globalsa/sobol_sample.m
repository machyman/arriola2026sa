function X = sobol_sample(M, m, lb, ub)
%SOBOL_SAMPLE  Scrambled Sobol' sample in a rectangular parameter domain.
%   Returns the first M points of a scrambled Sobol' sequence, scaled to
%   the box [lb(1),ub(1)] x ... x [lb(m),ub(m)].  This is the default
%   sampler of the book (Section 9.2): for PRCC, for Monte Carlo
%   propagation, and for the training runs of a surrogate model.
%   SALTELLI_SAMPLE uses the same construction for Sobol indices.
%
%   X = SOBOL_SAMPLE(M, m, LB, UB) returns an M-by-m sample matrix.
%
%   Inputs:
%       M  - number of sample points; use a power of two (integer >= 1)
%       m  - number of parameters (integer >= 1)
%       lb - 1-by-m lower bound vector
%       ub - 1-by-m upper bound vector (must exceed lb entry-wise)
%
%   Outputs:
%       X - M-by-m sample matrix; each row is one parameter vector, and
%           each row is uniformly distributed on the box
%
%   Notes:
%       - The sequence is scrambled with the random linear scramble and
%         digital shift of Matousek ('MatousekAffineOwen'), which keeps the
%         net property and makes each point uniform on the box.
%       - The first point is kept and no points are skipped: skipping
%         breaks the net property (Owen 2022).  A warning is issued when M
%         is not a power of two, since a net is balanced only in complete
%         blocks of 2^k points.
%       - For an error bar, repeat the whole computation under independent
%         scrambles (different rng seeds), not by resampling rows.
%       - Call rng(seed) before SOBOL_SAMPLE to fix the scramble.
%       - Requires the Statistics and Machine Learning Toolbox (SOBOLSET).
%         Without it the function warns and returns plain random points.
%
%   Example:
%       rng(42);
%       p   = sir_nominal();
%       lb  = 0.5 * [p.c, p.beta, p.tau_R, p.tau_m];
%       ub  = 1.5 * [p.c, p.beta, p.tau_R, p.tau_m];
%       X   = sobol_sample(256, 4, lb, ub);
%       % X(i,:) is the i-th parameter combination to evaluate
%
%   References:
%       Owen, A.B. (1998). Scrambling Sobol' and Niederreiter-Xing points.
%       Journal of Complexity 14(4):466-489.
%       Owen, A.B. (2022). On dropping the first Sobol' point. In Monte
%       Carlo and Quasi-Monte Carlo Methods (MCQMC 2020), Springer
%       Proceedings in Mathematics & Statistics 387, 71-86.
%
%   See also: SALTELLI_SAMPLE, LHS_SAMPLE, COMPUTE_PRCC, SOBOL_JANSEN

%% --- Input validation --------------------------------------------------
validateattributes(M, {'numeric'},{'scalar','integer','>=',1},'sobol_sample','M');
validateattributes(m, {'numeric'},{'scalar','integer','>=',1},'sobol_sample','m');
lb = lb(:)';  ub = ub(:)';
if numel(lb) ~= m || numel(ub) ~= m
    error('sobol_sample:DimensionMismatch', ...
          'LB and UB must each have %d elements.', m);
end
if any(lb >= ub)
    error('sobol_sample:InvalidBounds', ...
          'Each lb(j) must be strictly less than ub(j).');
end
if bitand(M, M - 1) ~= 0
    warning('sobol_sample:NotPowerOfTwo', ...
            ['M = %d is not a power of two; the Sobol'' net is balanced ', ...
             'only in complete blocks of 2^k points.'], M);
end

%% --- Generate the unit sample in [0,1]^m --------------------------------
if license('test', 'Statistics_Toolbox')
    p = scramble(sobolset(m), 'MatousekAffineOwen');   % no Skip, no Leap
    U = net(p, M);                                     % first M points
else
    warning('sobol_sample:NoStatsTB', ...
            ['Statistics Toolbox not available (SOBOLSET). ', ...
             'Using plain random sampling.']);
    U = rand(M, m);
end

%% --- Scale to [lb, ub] ------------------------------------------------
X = lb + U .* (ub - lb);
end
