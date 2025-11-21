import biblioteca_mat as bibli
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
import math 

a = 30
b = 20

print(f"A soma deu: {bibli.somar(a,b)}")

print(f"A subtração deu: {bibli.subtrair(a,b)}")

print(f"Um número aleatório de 1000 a 1005: {bibli.aleatorio(1000, 1005)}")

print(f"A multiplicação deu: {bibli.multiplicar(a,b)}")

print(f"A divisão deu: {bibli.dividir(a,b)}")

x_rad = [math.radians(i) for i in range(0, 361, 4)]

y_sen = [bibli.seno(x) for x in x_rad]
y_cos = [bibli.cosseno(x) for x in x_rad]
y_tan = [bibli.tangente(x) for x in x_rad]

dados = pd.DataFrame({
    'Ângulo (rad)': x_rad,
    'Sen': y_sen,
    'Cos': y_cos,
    'Tan': y_tan
})

plt.figure(figsize=(12, 8))
sns.set_theme(style="whitegrid")

sns.lineplot(data=dados, x='Ângulo (rad)', y='Sen', label='Sen', linewidth=2.5)
sns.lineplot(data=dados, x='Ângulo (rad)', y='Cos', label='Cos', linewidth=2.5)
sns.lineplot(data=dados, x='Ângulo (rad)', y='Tan', label='Tan', linewidth=2.5, linestyle='--')

plt.title('Gráfico das Funções Trigonométricas')
plt.xlabel('Ângulo em Radianos')
plt.ylabel('Valor da Função')
plt.legend()

plt.show()
