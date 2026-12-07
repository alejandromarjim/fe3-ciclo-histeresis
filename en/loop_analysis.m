% Oscilloscope data: columns t, Vx (across R1), Vy (across C)
d  = readmatrix('ciclo.csv');
t  = d(:,1);
Vx = d(:,2) - mean(d(:,2));    % centre the loop
Vy = d(:,3) - mean(d(:,3));

% Bench data (replace with your own)
N1 = 300;  N2 = 50;            % turns
l  = 0.10;                     % mean length (m)
A  = 1.0e-4;                   % cross-section (m^2)
R1 = 1.0;  R2 = 100e3;  C = 1e-6;

H = N1 * Vx / (R1 * l);        % A/m
B = R2 * C * Vy / (N2 * A);    % T
plot(H, B);  grid on;
xlabel('H (A/m)');  ylabel('B (T)');

% Area of a single period (f = 50 Hz)
k = t < t(1) + 1/50;
w = polyarea(H(k), B(k));      % J/m^3 per cycle
fprintf('Loss per cycle: %.1f J/m^3\n', w);
