function [rarea_modificata, risultato_media, numero_valori_validi, numero_valori_non_validi, media_valori_validi] = post_process(rarea, dimensione_kernel, valore_minimo, valore_massimo)
    % Funzione per calcolare la convoluzione bidimensionale con una matrice del kernel
    % media basata sulla distanza, e per calcolare statistiche sui valori della matrice.
    % Sostituisce anche i valori che si discostano con -inf nella matrice originale.
    %
    % Input:
    %   rarea - Matrice di input
    %   dimensione_kernel - Dimensione della matrice del kernel
    %   valore_minimo - Valore minimo per sostituzione con -inf
    %   valore_massimo - Valore massimo per sostituzione con -inf
    %
    % Output:
    %   rarea_modificata - Matrice di input modificata con valori sostituiti con -inf
    %   risultato_media - Matrice risultante dalla convoluzione
    %   numero_valori_validi - Numero di valori validi nella matrice
    %   numero_valori_non_validi - Numero di valori non validi nella matrice
    %   media_valori_validi - Media dei valori validi nella matrice

    %% MATRICE KERNEL  
    % Calcola il centro della matrice del kernel
    centro_kernel = (dimensione_kernel + 1) / 2;

    % Creazione della matrice del kernel media con pesi basati sulla distanza
    matrice_kernel_media = zeros(dimensione_kernel, dimensione_kernel);

    % Calcola i pesi basati sulla distanza dal centro
    for riga = 1:dimensione_kernel
        for colonna = 1:dimensione_kernel
            distanza = sqrt((riga - centro_kernel)^2 + (colonna - centro_kernel)^2);
            peso = exp(-distanza);  % Utilizza una funzione gaussiana per pesi decrescenti
            matrice_kernel_media(riga, colonna) = peso;
        end
    end

    % Normalizza la matrice del kernel media in modo che la somma dei pesi sia 1
    matrice_kernel_media = matrice_kernel_media / sum(matrice_kernel_media(:));

    %% Convoluzione bidimensionale
    
    risultato_media = conv2(rarea, matrice_kernel_media, 'same');

    % Identifica e sostituisci i valori fuori dal range con -inf
    risultato_media((risultato_media <= valore_minimo) & (risultato_media >= valore_massimo)) = NaN;

    %% Sostituzione dei valori nella matrice originale
    rarea_modificata = rarea;  % Copia della matrice originale
    rarea_modificata(isnan(risultato_media)) = NaN;

    %% Calcolo delle statistiche
    % Seleziona i valori dalla matrice di partenza dove il risultato è -inf
    valori_non_validi = rarea_modificata(isnan(risultato_media));
    numero_valori_non_validi = length(valori_non_validi);

    % Seleziona i valori dalla matrice di partenza dove il risultato non è -inf
    valori_validi = rarea_modificata(~isnan(risultato_media));
    numero_valori_validi = length(valori_validi);

    % Calcola la media dei valori validi
    media_valori_validi = mean(valori_validi);

    %% Visualizzazione dei risultati
    figure('Name', 'Risultato della Convoluzione', 'NumberTitle', 'off', 'Position', [200, 100, 800, 600]);
    surf(rarea_modificata, 'FaceColor', '[0.80 0.80 0.90]', 'EdgeColor', 'none', 'EdgeLighting', "flat", 'AmbientStrength', 0.3, 'SpecularStrength', 0.2);
    xlabel('X');
    ylabel('Y');
    zlabel('Valore');
    view([45 15]);
    axis equal;
    light('Position', [1 1 1], 'Style', 'infinite');
    rotate3d on;
    title('Risultato della Convoluzione Media con Sostituzione');

    figure;
    imagesc(rarea_modificata);
    colormap('jet');
    colorbar;
    title('Matrice Risultante');
    xlabel('Asse X');
    ylabel('Asse Y');

    %% Stampa delle statistiche
    disp('Numero di Valori Totali:');
    disp(numero_valori_validi + numero_valori_non_validi);
    disp('Numero di Valori Validi:');
    disp(numero_valori_validi);
    disp('Numero di Valori non Validi:');
    disp(numero_valori_non_validi);
    disp('Media dei Valori Validi:');
    disp(media_valori_validi);
end


