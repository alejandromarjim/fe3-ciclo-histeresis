% Datos del osciloscopio: columnas t, Vx (en R1), Vy (en C)
d  = readmatrix('ciclo.csv');
t  = d(:,1);
Vx = d(:,2) - mean(d(:,2));    % centrar el ciclo
Vy = d(:,3) - mean(d(:,3));

% Datos del puesto (sustituir por los propios)
N1 = 300;  N2 = 50;            % espiras
l  = 0.10;                     % longitud media (m)
A  = 1.0e-4;                   % seccion (m^2)
R1 = 1.0;  R2 = 100e3;  C = 1e-6;

H = N1 * Vx / (R1 * l);        % A/m
B = R2 * C * Vy / (N2 * A);    % T
plot(H, B);  grid on;
xlabel('H (A/m)');  ylabel('B (T)');

% Area de un solo periodo (f = 50 Hz)
k = t < t(1) + 1/50;
w = polyarea(H(k), B(k));      % J/m^3 por ciclo
fprintf('Perdida por ciclo: %.1f J/m^3\n', w);
