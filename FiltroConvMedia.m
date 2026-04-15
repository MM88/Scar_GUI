
% Definisci le due matrici da convolvere

matrice1 = rarea;  % Matrice Input

%% MATRICE KERNEL  
% Dimensione desiderata per la matrice del kernel
dimensione_kernel = 15;  % Cambia la dimensione se necessario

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

% Visualizza la matrice del kernel media
% disp('Matrice del Kernel Media con Pesos Basati sulla Distanza:');
% disp(matrice_kernel_media);

%% 
matrice2 = matrice_kernel_media; 

% Calcola la media dei valori della matrice rarea
media_rarea = mean(rarea,"all");

% Visualizza la media dei valori della matrice rarea
disp('Media dei Valori della Matrice Rarea:');
disp(media_rarea);


% Esegui la convoluzione bidimensionale con la media
risultato_media = conv2(matrice1, matrice2, 'same');

% Definisci il range di valori da considerare
valore_minimo = -0.001;
valore_massimo = 0.001;

% Identifica e sostituisci i valori nel range con -inf
risultato_media((risultato_media >= valore_minimo) & (risultato_media <= valore_massimo)) = -inf;

%% 
% Visualizza le matrici originali e il risultato modificato
% disp('Matrice 1:');
% disp(matrice1);
 
%disp('Matrice 2 (Kernel Media):');
%disp(matrice2);

% disp('Risultato della Convoluzione Media con Sostituzione:');
% disp(risultato_media);

%% 
% Seleziona i valori dalla matrice di partenza dove il risultato è -inf
valori_non_validi = matrice1(risultato_media == -inf);

% Calcola quanti sono i valori non validi rispetto a quelli di partenza
numero_valori_non_validi = length(valori_non_validi);

% Seleziona i valori dalla matrice di partenza dove il risultato non è -inf
valori_validi = matrice1(risultato_media ~= -inf);

% Calcola quanti sono i valori validi rispetto a quelli di partenza
numero_valori_validi = length(valori_validi);

% Numero valori totali 

numero_valori_totali = numero_valori_validi + numero_valori_non_validi;

% Visualizza il numero di valori validi e non validi
disp('Numero di Valori:');
disp(numero_valori_totali);
disp('Numero di Valori Validi:');
disp(numero_valori_validi);
disp('Numero di Valori non Validi:');
disp(numero_valori_non_validi);

% Calcola la media dei valori validi
media_valori_validi = mean(valori_validi);

% Visualizza la media dei valori validi
disp('Media dei Valori Validi:');
disp(media_valori_validi);

% Plotta la matrice risultante
figure;
imagesc(risultato_media);
colormap('jet');
colorbar;

% Aggiungi titoli e label agli assi (opzionale)
title('Matrice Risultante');
xlabel('Asse X');
ylabel('Asse Y');


