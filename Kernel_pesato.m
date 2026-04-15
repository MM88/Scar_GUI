% Dimensione desiderata per la matrice del kernel
dimensione_kernel = 1;  % Cambia la dimensione se necessario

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
disp('Matrice del Kernel Media con Pesos Basati sulla Distanza:');
disp(matrice_kernel_media);
