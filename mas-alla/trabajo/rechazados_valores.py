AZ, NA, MO, GR, VE = '#1d4ed8', '#c2410c', '#7e22ce', '#4b505c', '#15803d'
pc = lambda v, k=1: f'{100 * v:.{k}f}%'
V.update(d_ap=pc(ap.cae.mean()), d_re=pc(real), d_to=pc(s.cae.mean()), pb=pc(base.predict(rz).mean()), pi=pc(ideal.predict(rz).mean()), pw=pc(pesos.predict(rz).mean()), p2=pc(parcelas(2.0).predict(rz).mean()), ps=pc(siembra.predict(rz).mean()), nsem=len(sembrados), csem=int(sembrados.cae.sum()), factor=f'{real / base.predict(rz).mean():.1f}')
sr = politicas['solo con lo registrado']; mm = ajusta(s[sr]).predict(s)
V.update(g_ap=pc(gini(s.cae[sr], mm[sr])), g_to=pc(gini(s.cae, mm)), perdida=f'{perdida:,.0f}'.replace(',', ' '), ingreso=f'{ingreso:,.0f}'.replace(',', ' '), neto=f'{perdida-ingreso:,.0f}'.replace(',', ' '))
q = pd.qcut(-puntaje, 10, labels=range(1, 11)); xs = list(range(1, 11))
prom = lambda p: [100 * x for x in pd.Series(np.asarray(p)).groupby(np.asarray(q)).mean()]
V['fig_pd'] = lineas([('solo aprobados', prom(base.predict(s)), NA, False), ('con siembra', prom(siembra.predict(s)), AZ, False), ('lo que ocurre', prom(s.cae), GR, True)], xs, eje_x='grupo de solicitudes, de menor a mayor riesgo registrado', cada=1, titulo='PD por grupo de solicitudes')
