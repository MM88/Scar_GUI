function [weight] = gaussflt2Dwght(gaussxy,nicut)
% GWFISOLIN ISO 16610-21 Open profile Gaussian filter weight function value
%
% SYNTAX function [weight] = gwfisolin( x,lc )
%   X - distance from center of weight function
%   LC - cut-off wave length
%   WEIGHT - weight function value
%
% Equation:
% WEIGHT = EXP(-PI*(X/(ALFA*LC)).^2)/(ALFA*LC); 
% Where

% ---------- BEGIN CODE ----------

[X,Y] = meshgrid(gaussxy,gaussxy);           % Create symetrical grid
alpha=sqrt(log(2)/pi);
weight = exp(-(pi/alpha^2)*((X.^2+Y.^2)/(nicut^2)))/(alpha*nicut)^2;

% ---------- END OF CODE ----------