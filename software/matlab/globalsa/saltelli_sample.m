function [A, B] = saltelli_sample(M, m, lb, ub, use_qmc)
%SALTELLI_SAMPLE  Generate A and B sample matrices for Sobol analysis.
%   Builds the two base M-by-m sample matrices A and B needed by
%   SOBOL_JANSEN for variance-based global sensitivity analysis.
%   The total number of model evaluations is M*(m+2).
%
%   [A, B] = SALTELLI_SAMPLE(M, m, LB, UB) generates A and B as the two
%   halves of one scrambled Sobol' sample in 2m dimensions (the default;
%   requires Statistics Toolbox), with plain random sampling as a fallback.
%
%   [A, B] = SALTELLI_SAMPLE(M, m, LB, UB, USE_QMC) with USE_QMC=false
%   uses two independent Latin hypercube samples instead, the alternative
%   that Section 9.2.3 compares.
%
%   Inputs:
%       M        - number of samples per matrix; a power of two (>= 128
%                  recommended)
%       m        - number of parameters (integer >= 1)
%       lb       - 1-by-m vector of lower bounds
%       ub       - 1-by-m vector of upper bounds
%       use_qmc  - logical: scrambled Sobol' (true) or LHS (false)
%                  [default: true]
%
%   Outputs:
%       A - M-by-m sample matrix (scaled to [lb, ub])
%       B - M-by-m sample matrix (same distribution)
%
%   Notes:
%       - Each row of [A, B] is uniform on the 2m-dimensional box, which is
%         all the Jansen estimators need; on the default path A and B are
%         the two halves of one scrambled net, not independent draws
%         (Section 9.2.2).
%       - The sequence is used from its first point, with no Skip: skipping
%         breaks the net property (Owen 2022).
%       - For confidence intervals, repeat under independent scrambles.
%       - Set rng(seed) before calling to fix the scramble.
%
%   Example:
%       rng(42);
%       [A, B] = saltelli_sample(1024, 4, zeros(1,4), ones(1,4));
%       % Use with sobol_jansen:
%       [S1, ST] = sobol_jansen(@my_model, A, B);
%
%   Reference: Saltelli, A. et al. (2002). Computer Physics Comm. 145:280.
%   See also: SOBOL_JANSEN, SOBOL_SAMPLE, LHS_SAMPLE, MORRIS_SCREENING

% Default to the scrambled Sobol' path.  Section 9.2 makes it the book's
% default sampler and justifies a power-of-two M by its balance property,
% so the shipped default must be the sampler the book describes.
if nargin < 5, use_qmc = true; end

%% --- Input validation --------------------------------------------------
validateattributes(M, {'numeric'}, {'scalar','integer','>=',10}, ...
                   'saltelli_sample','M');
validateattributes(m, {'numeric'}, {'scalar','integer','>=',1}, ...
                   'saltelli_sample','m');
lb = lb(:)';  ub = ub(:)';  % ensure row vectors
if numel(lb) ~= m || numel(ub) ~= m
    error('saltelli_sample:DimensionMismatch', ...
          'LB and UB must each have %d elements.', m);
end
if any(lb >= ub)
    error('saltelli_sample:InvalidBounds', ...
          'Each LB(j) must be strictly less than UB(j).');
end

%% --- Sampling in [0,1]^m ----------------------------------------------
has_stats_tb = license('test','Statistics_Toolbox');

if use_qmc && bitand(M, M - 1) ~= 0
    warning('saltelli_sample:NotPowerOfTwo', ...
            'M = %d is not a power of two; the Sobol'' net is balanced only in blocks of 2^k.', M);
end
if use_qmc && has_stats_tb
    % Scrambled Sobol' (Section 9.2.2): one net in 2m dimensions, used from its
    % first point; A and B are its two halves.
    sob = scramble(sobolset(2*m), 'MatousekAffineOwen');
    U   = net(sob, M);   % M-by-2m in [0,1]
    U_A = U(:, 1:m);
    U_B = U(:, m+1:2*m);
elseif has_stats_tb
    % Latin hypercube, the alternative of Section 9.2.3 (use_qmc = false)
    U_A = lhsdesign(M, m);
    U_B = lhsdesign(M, m);
else
    % Plain random (Statistics Toolbox not available)
    warning('saltelli_sample:NoStatsTB', ...
            'Statistics Toolbox not found. Using plain random sampling.');
    U_A = rand(M, m);
    U_B = rand(M, m);
end

%% --- Scale to [lb, ub] ------------------------------------------------
range = ub - lb;   % 1-by-m
A = lb + U_A .* range;
B = lb + U_B .* range;
end
