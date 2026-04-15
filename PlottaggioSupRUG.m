
[Rowswarea_s,Colsware_s]=size(warea_s);

yspacewarea_s= 0:dx:(Rowswarea_s*dx-dx);
xspacewarea_s= 0:dx:(Colsware_s*dx-dx);

%Superficie originale

subplot(3,2,[1,2])
surf(compxImportSurfCrop,compyImportSurfCrop,ImportSurfCrop,'FaceColor','[0.80 0.80 0.90]','EdgeColor','none','EdgeLighting',"flat",'AmbientStrength',0.3, 'SpecularStrength',0.2) 
xlabel('mm');
ylabel('mm');
zlabel('mm');
view([45 15]);
axis equal;
light('Position', [ 1 1 1], 'Style', 'infinite'); 
rotate3d on;
title("Superficie Importata Tagliata");

%Superficie rarea_s

subplot(3,2,3);
surf(xrarea_s,yrarea_s,rarea_s,'FaceColor','[0.80 0.80 0.90]','EdgeColor','none','EdgeLighting',"flat",'AmbientStrength',0.3, 'SpecularStrength',0.2); 
xlabel('mm');
ylabel('mm');
zlabel('mm');
view([45 15]);
axis equal;
light('Position', [1 1 1], 'Style', 'infinite'); 
rotate3d on;
title('rarea_s');


%Superficie warea_s

subplot(3,2,4);
surf(xspacewarea_s,yspacewarea_s,warea_s,'FaceColor','[0.80 0.80 0.90]','EdgeColor','none','EdgeLighting',"flat",'AmbientStrength',0.3, 'SpecularStrength',0.2); 
xlabel('mm');
ylabel('mm');
zlabel('mm');
view([45 15]);
axis equal;
light('Position', [1 1 1], 'Style', 'infinite'); 
rotate3d on;
title('warea_s');


%Superficie rarea

subplot(3,2,5);
surf(xrarea,yrarea,rarea,'FaceColor','[0.80 0.80 0.90]','EdgeColor','none','EdgeLighting',"flat",'AmbientStrength',0.3, 'SpecularStrength',0.2); 
xlabel('mm');
ylabel('mm');
zlabel('mm');
view([45 15]);
axis equal;
light('Position', [1 1 1], 'Style', 'infinite'); 
rotate3d on;
title('rarea');

%Superficie warea

subplot(3,2,6);
surf(xspacewarea,yspacewarea,warea,'FaceColor','[0.80 0.80 0.90]','EdgeColor','none','EdgeLighting',"flat",'AmbientStrength',0.3, 'SpecularStrength',0.2); 
xlabel('mm');
ylabel('mm');
zlabel('mm');
view([45 15]);
axis equal;
light('Position', [1 1 1], 'Style', 'infinite'); 
rotate3d on;
title('warea');

