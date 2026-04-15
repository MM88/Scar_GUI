% Definisci le due matrici da convolvere
matrice1 = randn(10, 10);  % Matrice casuale 5x5 
matrice2 = [0,0,0;0,1,0;0,0,0];  % Matrice del kernel 

% Esegui la convoluzione bidimensionale
risultato_conv = conv2(matrice1, matrice2, 'same');

% Visualizza le matrici originali e il risultato della convoluzione
disp('Matrice 1:');
disp(matrice1);

disp('Matrice 2 (Kernel):');
disp(matrice2);

disp('Risultato della Convoluzione:');
disp(risultato_conv);
