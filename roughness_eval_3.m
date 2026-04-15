% Importazione FILE
function [res,Sa,Sq,Ssk,Sku] = roughness_eval_3(file)
    dx=0.5;
    dy=dx;
    filename=file;
    
    ImportSurf=import_stl(convertCharsToStrings(filename),dx);  % Need stlread.m function
    
    %% 
    [RImp,CImp]=size(ImportSurf);
    compyImp= 0:dx:(RImp*dx-dx);
    compxImp= 0:dx:(CImp*dx-dx);
    
    % Rimozione Cornice 
    
    elecropx=1;    % Num elem in x to delete
    elecropy=1;    % Num elem in y to delete
    
    ImportSurfCrop=ImportSurf((elecropx):RImp-elecropx,elecropy:CImp-elecropy);  % Matrice iniziale senza il bordo
      
    [RImportSurfCrop,CImportSurfCrop]=size(ImportSurfCrop);
    
    compyImportSurfCrop= 0:dx:(RImportSurfCrop*dx-dx);
    compxImportSurfCrop= 0:dx:(CImportSurfCrop*dx-dx);
    
    % Re-name Components
    % z=ImportSurfCrop;           
    y=compyImportSurfCrop;      % Vector y
    x=compxImportSurfCrop;      % Vector z

      % Trova gli indici dei valori 0 nella matrice
    SurfNoZero = ImportSurfCrop; 
    zeroIndices = (ImportSurfCrop== 0);
    
    % Sostituisce i valori 0 con NaN
    SurfNoZero(zeroIndices) = NaN;
    z = SurfNoZero;                             % Surf
    [Rows,Cols]=size(SurfNoZero); 
    
    % disp(z);

    %% Remove Error - S-Filter
    
    Lc=0.5;
    lcut_s=0.5;
    
    [warea_s,rarea_s] = gaussflt2D(z,dx,lcut_s,Lc);
    [Rrarea_s,Crarea_s]=size(rarea_s);
    [Rowswarea_s,Colsware_s]=size(warea_s);
    
    yspacewarea_s= 0:dx:(Rowswarea_s*dx-dx);
    xspacewarea_s= 0:dx:(Colsware_s*dx-dx);
    
    xrarea_s= 0:dx:(Crarea_s*dx-dx);
    yrarea_s= 0:dx:(Rrarea_s*dx-dx);
    
    xfilt_s_real=x((((Cols-Crarea_s)/2)+1):(Cols-(Cols-Crarea_s)/2));
    yfilt_s_real=y((((Rows-Rrarea_s)/2)+1):(Rows-(Rows-Rrarea_s)/2));
    
    % disp(rarea_s);

    %% Remove Form and Ondulation - L-Filter
    
    Lc=0.5;
    lcut=7.5;
    
    [warea,rarea] = gaussflt2D(warea_s,dx,lcut,Lc);
    [Rrarea,Crarea]=size(rarea);
    
    xrarea= 0:dx:(Crarea*dx-dx);
    yrarea= 0:dx:(Rrarea*dx-dx);
    
    x_real=xfilt_s_real((((Crarea_s-Crarea)/2)+1):(Crarea_s-(Crarea_s-Crarea)/2));
    y_real=yfilt_s_real((((Rrarea_s-Rrarea)/2)+1):(Rrarea_s-(Rrarea_s-Rrarea)/2));
    
    [Rowswarea,Colsware]=size(warea);
    
    yspacewarea= 0:dx:(Rowswarea*dx-dx);
    xspacewarea= 0:dx:(Colsware*dx-dx);
    
    %% Calcolo Parametri Oggettivi
    
       A=rarea;
    [elex,eley]=size(A);
    % media=mean(A(:));            % PERCHE NORMALIZZARE SULLA MEDIA DI A?
    % A=A-mean(A(:),'omitnan');    % NON CAPISCO QUESTO PASSAGGIO (non necessario se fatto in python)
    
    %PARAMETRI ASSOLUTI
    valid_elements = ~isnan(A);  % Trova gli indici degli elementi non NaN

    Media=mean(A(valid_elements),"all");                   % ??? non torna perchè sempre 0
    
    Sv=abs(min(A(:),[],'omitnan'));
    Sp=abs(max(A(:),[],'omitnan'));
    Sz=Sp+Sv;

    
    Sa = sum(sum(abs(A(valid_elements)))) / (elex * eley);
    Sq=sqrt(sum(sum((A(valid_elements)).^2))/(elex*eley));
    
    %PARAMETRI GEOMETRICI
    Ssk=sum(sum((A(valid_elements)).^3))/(elex*eley*Sq^3);
    Sku=sum(sum((A(valid_elements)).^4))/(elex*eley*Sq^4);


    %% Visualizza i risultati a schermo
    % 
    % disp('PARAMETRI ASSOLUTI:');
    % disp(['Media: ', num2str(Media)]);
    % disp(['Sv: ', num2str(Sv)]);
    % disp(['Sp: ', num2str(Sp)]);
    % disp(['Sz: ', num2str(Sz)]);
    % disp(['Sa: ', num2str(Sa)]);
    % disp(['Sq: ', num2str(Sq)]);
    % disp('PARAMETRI GEOMETRICI:');
    % disp(['Ssk: ', num2str(Ssk)]);
    % disp(['Sku: ', num2str(Sku)]);

    %% Visualizza i risultati in una finestra GUI
    
    % Creazione di una nuova figura GUI
    figure('Name', 'Risultati Analisi', 'NumberTitle', 'off', 'Position', [100, 100, 800, 600]);
    
    % % Visualizzazione dei parametri in un pannello di testo
    % paramPanel = uipanel('Title', 'Parametri', 'Position', [0.05, 0.05, 0.9, 0.4]);
    % paramText = uicontrol(paramPanel, 'Style', 'text', 'Position', [10, 10, 400, 200]);
    paramString = sprintf(['PARAMETRI ASSOLUTI:\n', 'Media: %.2f\nSa: %.2f\nSq: %.2f\nPARAMETRI GEOMETRICI:\nSsk: %.2f\nSku: %.2f'], Media, Sa, Sq, Ssk, Sku);
     % paramString = sprintf(['PARAMETRI ASSOLUTI:\n', 'Media: %.2f\nSv: %.2f\nSp: %.2f\nSz: %.2f\nSa: %.2f\nSq: %.2f\nPARAMETRI GEOMETRICI:\nSsk: %.2f\nSku: %.2f'], Media, Sv, Sp, Sz, Sa, Sq, Ssk, Sku);
    res = paramString;
    % set(paramText, 'String', paramString, 'FontSize', 12);
    
    % Visualizzazione dei grafici in un pannello separato
    
    graphPanel = uipanel('Title', 'Grafici', 'Position', [0.05, 0.05, 0.9, 0.8]);
    
    subplot(3, 2, [1, 2], 'Parent', graphPanel);
    surf(compxImportSurfCrop, compyImportSurfCrop, ImportSurfCrop, 'FaceColor', '[0.80 0.80 0.90]', 'EdgeColor', 'none', 'EdgeLighting', "flat", 'AmbientStrength', 0.3, 'SpecularStrength', 0.2);
    xlabel('mm');
    ylabel('mm');
    zlabel('mm');
    view([45 15]);
    axis equal;
    light('Position', [1 1 1], 'Style', 'infinite');
    rotate3d on;
    title( "Superficie Importata Tagliata");
    
    %Superficie rarea_s
    
    subplot(3,2,3,'Parent', graphPanel);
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
    
    subplot(3,2,4,'Parent', graphPanel);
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
    
    subplot(3,2,5,'Parent', graphPanel);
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
    
    subplot(3,2,6,'Parent', graphPanel);
    surf(xspacewarea,yspacewarea,warea,'FaceColor','[0.80 0.80 0.90]','EdgeColor','none','EdgeLighting',"flat",'AmbientStrength',0.3, 'SpecularStrength',0.2); 
    xlabel('mm');
    ylabel('mm');
    zlabel('mm');
    view([45 15]);
    axis equal;
    light('Position', [1 1 1], 'Style', 'infinite'); 
    rotate3d on;
    title('warea');
    
    % Impedisce la chiusura della finestra GUI finché non viene premuto un pulsante di chiusura
    uicontrol('Style', 'pushbutton', 'String', 'Chiudi', 'Position', [700, 10, 80, 30], 'Callback', 'close(gcf)');
  
end
