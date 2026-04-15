function [warea,rarea] = gaussflt2D(A,dx,lcut,Lc)
% GAUSSFLT2D ISO 16610-61 Areal Gaussian filter
%
% SYNTAX [warea,cropImm] = gaussflt2D(Imm,dx,lcut,Lc)
%   
%   Imm - Original Imm - Matrix [n*m]
%                      - Equidistant spaced
%   dx - Measuring point distance [mm]
%   lcut - Cut-off wave lenght [mm]
%   warea - filtered area - Matrix [p*q] 
%   Lc - Truncating constant by ISO 16610-61 [Default 0.5]
%


% --- Begin Code --- 
% --- Weight function preparation ---

% Lc = 1;                 % Truncating constant
% lcut =0.8;              % Cut-off wave length
% dx=0.02;                % Measuring point distance

if lcut==0
    warea=A;
    [r,c]=size(A);
    rarea=zeros(r,c);
    CropImm=A;

else
    lcuttr=Lc*lcut;                     % Trucated cut-off wave length
    nicut=dx^-1*lcut;                   % Cut-off wave length in point interval number expesssed
    nicuttr=dx^-1*lcuttr;               % Truncated cut-off point interval number

    gaussxylim  = round( nicuttr);

    gaussxy = -gaussxylim : gaussxylim; % Odd numbered symetrical weight function xy ordinate

    f = gaussflt2Dwght(gaussxy,nicut);  % Weight funcion values
    f=f/sum(f,'all');                                   % Weight function normalization

    [RowsA,ColsA] = size(A);

% Tagliare dei bordi se serve
 %cutedge=10;
 %B=A(cutedge:RowsA-cutedge, cutedge:ColsA-cutedge);
 %[~,~] = size(B);

    warea = conv2(A,f,'valid');


    [Rowsf,Colsf] = size(f);

    CropImm=A((Rowsf+1)/2:RowsA-(Rowsf-1)/2,(Colsf+1)/2:ColsA-(Colsf-1)/2);

    rarea=CropImm-warea;
end

end
