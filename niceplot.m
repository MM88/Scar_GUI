function niceplot(warea_final,z_initial,dx)


% % Superficie di interesse finale
a=warea_final;
% % Superficie di partenza
b=z_initial;
% Samplung Space
dx=dx;

dy=dx;

xa=size(a,1);
ya=size(a,2);

xb=size(b,1);
yb=size(b,2);

xf=0:dx:(xb*dx-dx);
yf=0:dx:(yb*dy-dy);

start=(xb-xa)/2;

xf_crop = xf((start+1):xb-start);
yf_crop = yf((start+1):yb-start);

close all
% b_crop = b(65:size(b,1)-64,65:size(b,2)-64);
b_crop = b((start+1):size(b,1)-start,(start+1):size(b,2)-start);
d=a-b_crop;

d_int = d-min(min(d));
d_int = d_int/max(max(d_int));

d_int = uint8(d_int*256);

rd = ind2rgb(d_int,jet);
not_rd = padarray(ones(size(rd))*NaN,[start,start],1);


close all

surf(yf,xf,b,not_rd,'EdgeColor','none','EdgeLighting',"flat",'AmbientStrength',0.3, 'SpecularStrength',0.2,'FaceAlpha',0.8)
hold on
surf(yf_crop,xf_crop,a,rd,'EdgeColor','none','EdgeLighting',"flat",'AmbientStrength',0.3, 'SpecularStrength',0.2)
xlabel('mm')
ylabel('mm')
zlabel('mm')
view([30 40]);
axis equal
light('Position', [0 0 1], 'Style', 'infinite'); 
rotate3d on
hold off
title('Final surface vs Original')
colorbar
min1=min(min(d));
max1=max(max(d));
colormap jet
c=colorbar;
caxis([min1 max1]);
c.Label.String = 'mm';

end