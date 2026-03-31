import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# Funções Analíticas
# ==========================================
def analitica_stokes(t, St):
    """Solução exata para Re -> 0"""
    return 1.0 - np.exp(-t / St)

def analitica_oseen(t, St, Res):
    """Solução exata para Re != 0 (Equação de Ricatti)"""
    v_star = (-1 + np.sqrt(1 + 1.5 * Res)) / (0.75 * Res)
    Q = (3 * Res) / (8 * St)
    P = -(3 * Res * v_star) / (4 * St) - (1 / St)
    
    term = (Q / P) + ((-1 / v_star) - (Q / P)) * np.exp(-P * t)
    return v_star + 1 / term

# ==========================================
# Métodos Numéricos (RK4)
# ==========================================
def f_derivada(v, St, Res=0.0):
    """Função que representa dv/dt = f(t,v)"""
    if Res == 0:
        return (1 - v) / St
    else:
        return (1 - v - (3.0/8.0) * Res * v**2) / St

def resolver_rk4(St, Res, h, t_max):
    """Integração numérica usando Runge-Kutta de 4ª ordem"""
    t_vals = np.arange(0, t_max + h, h)
    v_vals = np.zeros(len(t_vals))
    v_vals[0] = 0.0 # Condição inicial v(0) = 0
    
    for i in range(len(t_vals) - 1):
        v = v_vals[i]
        
        # Etapas do RK4
        k1 = f_derivada(v, St, Res)
        k2 = f_derivada(v + 0.5 * k1 * h, St, Res)
        k3 = f_derivada(v + 0.5 * k2 * h, St, Res)
        k4 = f_derivada(v + k3 * h, St, Res)
        
        v_vals[i+1] = v + (h / 6.0) * (k1 + 2*k2 + 2*k3 + k4)
        
    return t_vals, v_vals

# ==========================================
# Execução das Análises Requisitadas
# ==========================================

# 1. Comparação Re->0 (Diferentes valores de St)
plt.figure(figsize=(10, 6))
t_max = 10
h = 0.1
for St in [0.5, 1.0, 2.0]:
    t_num, v_num = resolver_rk4(St, Res=0, h=h, t_max=t_max)
    v_ana = analitica_stokes(t_num, St)
    
    plt.plot(t_num, v_num, 'o', label=f'Numérico St={St}', markevery=5)
    plt.plot(t_num, v_ana, '-', label=f'Analítico St={St}')

plt.title("Re -> 0: Numérico vs Analítico")
plt.xlabel("Tempo Adimensional (t*)")
plt.ylabel("Velocidade Adimensional (v*)")
plt.legend()
plt.grid(True)
plt.savefig('analise_1_stokes.png')
plt.show()

# 2. Efeito do passo de tempo (h)
plt.figure(figsize=(10, 6))
St_ref = 1.0
t_max_ref = 5
v_exato = analitica_stokes(t_max_ref, St_ref) # Valor exato em t=5

h_vals = [1.0, 0.5, 0.1, 0.05, 0.01]
erros = []

for h_step in h_vals:
    t_n, v_n = resolver_rk4(St_ref, Res=0, h=h_step, t_max=t_max_ref)
    erro_abs = abs(v_n[-1] - v_exato)
    erros.append(erro_abs)

plt.plot(h_vals, erros, 's-')
plt.xscale('log')
plt.yscale('log')
plt.title("Erro Absoluto vs Passo de Tempo (h)")
plt.xlabel("Passo de tempo h (log)")
plt.ylabel("Erro em t=5 (log)")
plt.grid(True, which="both", ls="--")
plt.savefig('analise_2_erros_h.png')
plt.show()

# 3, 4 e 5. Caso Inercial (Re != 0) e Desvio do Regime Assintótico
plt.figure(figsize=(10, 6))
St_ref = 1.0
t_max = 10
h = 0.05

# Limite assintótico
t_num, v_num_stokes = resolver_rk4(St_ref, Res=0, h=h, t_max=t_max)
plt.plot(t_num, v_num_stokes, 'k--', label='Re -> 0 (Stokes)')

for Res in [0.5, 1.0, 2.0]:
    t_num, v_num = resolver_rk4(St_ref, Res=Res, h=h, t_max=t_max)
    v_ana = analitica_oseen(t_num, St_ref, Res)
    
    plt.plot(t_num, v_num, 'x', label=f'Numérico Re_s={Res}', markevery=8)
    plt.plot(t_num, v_ana, '-', label=f'Analítico Re_s={Res}')

plt.title("Efeito Inercial (Re != 0): Validação e Comportamento")
plt.xlabel("Tempo Adimensional (t*)")
plt.ylabel("Velocidade Adimensional (v*)")
plt.legend()
plt.grid(True)
plt.savefig('analise_3_inercial.png')
plt.show()