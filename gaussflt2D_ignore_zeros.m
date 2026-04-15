function [warea, rarea] = gaussflt2D_ignore_zeros(A, dx, lcut, Lc)
    % GAUSSFLT2D_IGNORE_ZEROS ISO 16610-61 Areal Gaussian filter ignoring zero values
    %
    % SYNTAX [warea, rarea] = gaussflt2D_ignore_zeros(A, dx, lcut, Lc)
    %
    %   A - Original Matrix [n*m]
    %   dx - Measuring point distance [mm]
    %   lcut - Cut-off wave length [mm]
    %   warea - filtered area - Matrix [p*q]
    %   Lc - Truncating constant by ISO 16610-61 [Default 0.5]
    %

    % --- Begin Code ---
    if nargin < 4
        Lc = 0.5; % Default truncating constant
    end

    if lcut == 0
        warea = A;
        [r, c] = size(A);
        rarea = zeros(r, c);
        return;
    end

    % Truncating cut-off wave length
    lcuttr = Lc * lcut;
    % Cut-off wave length in point interval number
    nicut = dx^-1 * lcut;
    % Truncated cut-off point interval number
    nicuttr = dx^-1 * lcuttr;

    gaussxylim = round(nicuttr);

    % Odd numbered symmetrical weight function xy ordinate
    gaussxy = -gaussxylim : gaussxylim;

    % Weight function values
    f = gaussflt2Dwght(gaussxy, nicut);
    % Weight function normalization
    f = f / sum(f, 'all');

    [RowsA, ColsA] = size(A);

    % Create a mask for non-zero elements
    non_zero_mask = A ~= 0;

    % Replace zero values with NaN
    A_non_zero = A;
    A_non_zero(~non_zero_mask) = NaN;

    % Apply convolution ignoring NaNs (treat NaNs as zero)
    warea = conv2(A_non_zero, f, 'valid');

    % Compensate for the zeroes in the original data
    warea_sum = conv2(non_zero_mask, f, 'valid');
    warea = warea ./ warea_sum;

    % Restore the size of the output to match the input matrix
    [Rowsf, Colsf] = size(f);
    CropImm = A((Rowsf+1)/2:RowsA-(Rowsf-1)/2, (Colsf+1)/2:ColsA-(Colsf-1)/2);
    rarea = CropImm - warea;

    % Restore the zero values in the output matrix
    warea = padarray(warea, [floor(Rowsf/2), floor(Colsf/2)], NaN, 'both');
    warea(~non_zero_mask) = 0;
    rarea = padarray(rarea, [floor(Rowsf/2), floor(Colsf/2)], NaN, 'both');
    rarea(~non_zero_mask) = 0;
end

function f = gaussflt2Dwght(gaussxy, nicut)
    % Weight function calculation for the Gaussian filter
    [X, Y] = meshgrid(gaussxy, gaussxy);
    sigma = nicut / (2 * pi);
    f = exp(-(X.^2 + Y.^2) / (2 * sigma^2));
end
