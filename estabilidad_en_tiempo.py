#%%
import numpy as np
import matplotlib.pyplot as plt
def lector_espectros(archivo):
    datos = np.loadtxt(archivo, delimiter=',', skiprows=2)
    return datos[:, 0], datos[:, 1]

t_M17, A_M17 = lector_espectros('data/M17.txt')
t_M18, A_M18 = lector_espectros('data/M18.txt')
t_M19, A_M19 = lector_espectros('data/M19.txt')
t_M20, A_M20 = lector_espectros('data/M20.txt')
t_M21, A_M21 = lector_espectros('data/M21.txt')
t_M22, A_M22 = lector_espectros('data/M22.txt')
t_M23, A_M23 = lector_espectros('data/M23.txt')
t_M25, A_M25 = lector_espectros('data/M25.txt')

#%%

fig, ax = plt.subplots(figsize=(10, 5),constrained_layout=True)

ax.plot(t_M17, A_M17/max(A_M17),'.-', label='M17')
ax.plot(t_M18, A_M18/max(A_M18),'.-', label='M18')
ax.plot(t_M19, A_M19/max(A_M19),'.-', label='M19')
ax.plot(t_M20, A_M20/max(A_M20),'.-', label='M20')
ax.plot(t_M21, A_M21/max(A_M21),'.-', label='M21')
ax.plot(t_M22, A_M22/max(A_M22),'.-', label='M22')
ax.plot(t_M23, A_M23/max(A_M23),'.-', label='M23')
ax.plot(t_M25, A_M25/max(A_M25),'.-', label='M25')

axin=ax.inset_axes([0.5, 0.2, 0.47, 0.58])
axin.plot(t_M17, A_M17/max(A_M17),'.-')
axin.plot(t_M18, A_M18/max(A_M18),'.-')
axin.plot(t_M19, A_M19/max(A_M19),'.-')
axin.plot(t_M20, A_M20/max(A_M20),'.-')
axin.plot(t_M21, A_M21/max(A_M21),'.-')
axin.plot(t_M22, A_M22/max(A_M22),'.-')
axin.plot(t_M23, A_M23/max(A_M23),'.-')
axin.plot(t_M25, A_M25/max(A_M25),'.-')

axin.set_xlim(0, 1500)
axin.set_ylim(0.1, 1.05)
axin.grid()
ax.indicate_inset_zoom(axin, edgecolor='black', alpha=1)

ax.set_xlabel('Tiempo (s)')
ax.set_ylabel('Abs normalizada')
ax.grid()
ax.legend(frameon=True,shadow=True,ncol=8,loc='upper center')
ax.set_ylim(0, 1.12)
ax.set_xlim(0,14000 )
plt.title('Absorbancia normalizada vs tiempo')
plt.savefig('absorbancia_normalizada.png', dpi=300)
# %%
