AZ, NA, MO, GR, VE = '#1d4ed8', '#c2410c', '#7e22ce', '#4b505c', '#15803d'
pc = lambda v, k=1: f'{100 * v:.{k}f}%'
T = tabla.set_index('forma')
for k, n_ in (('c6', 'probar con 600 y elegir'), ('c18', 'probar con 1800 y elegir'), ('eps', '10% al azar'), ('th', 'Thompson')):
    V[k] = f'{T.loc[n_].iloc[0]:.0f}'; V[k + '_de'] = f'{T.loc[n_].iloc[1]:.0f}'; V[k + '_p'] = f'{T.loc[n_].iloc[2]:.1f}%'; V[k + '_fin'] = f'{T.loc[n_].iloc[3]:.0f}%'
xs = list(range(0, 61)); acum = lambda a: [0] + list(np.cumsum(a.mean(axis=0))[99::100] / 1000)
V['fig_regret'] = lineas([(n_, acum(res[n_][0]), c_, False) for n_, c_ in (('probar con 600 y elegir', MO), ('probar con 1800 y elegir', NA), ('10% al azar', VE), ('Thompson', AZ))], xs, eje_x='clientes atendidos (cientos)', sufijo='', cada=10, titulo='Miles de soles que se dejan de ganar, acumulados')
