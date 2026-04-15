function S=import_stl(TITLE,dx)
%% Import an STL mesh, returning a PATCH-compatible face-vertex structure

% Input:
% TITLE -> example filename='file_001.stl'
% dx -> The sampling spacing, in mm, must be the same in x-y direction
% Need stlread.m function


scala=dx^-1;

fv = stlread(TITLE);

V=fv.vertices;

% Mesh

colonne = V(:,1)-min(V(:,1));
righe = V(:,2)-min(V(:,2));
ZZ = V(:,3);

% if nargin==0
% scala=1;
% end

righe = round(righe*scala)+1;
colonne = round(colonne*scala);
% ZZ = ZZ;%*scala;

NR = max(righe);
NC = max(colonne);

S = zeros(NR,NC);

ID = righe+(colonne-1)*NR; ID=round(ID);
ID=max(ID,ones(size(ID)));


S(ID)=ZZ;
%S = flipud(S);
% superficie(S);
% imshow(S,[]);
% figure
% surf(S,'Edgecolor','interp','FaceColor','interp')
end
