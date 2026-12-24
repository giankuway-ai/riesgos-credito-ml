AZ, NA, MO, GR, VE = '#1d4ed8', '#c2410c', '#7e22ce', '#4b505c', '#15803d'
pc = lambda v, k=1: f'{100 * v:.{k}f}%'
V.update(real=f'{100*(verdad(27)-verdad(23)):.1f}', ingenuo=f'{efecto(solo_tasa, hist):.1f}', ajustado=f'{efecto(con_riesgo, hist):.1f}', exp=f'{100*(p27-p23):.1f}', lo=f'{100*(p27-p23-1.96*ee):.1f}', hi=f'{100*(p27-p23+1.96*ee):.1f}')
ih, ie, im = elegida(solo_tasa), elegida(curva_exp), int(real.argmax())
V.update(th=f'{tasas[ih]:.1f}', te=f'{tasas[ie]:.1f}', tm=f'{tasas[im]:.1f}', gh=f'{real[ih]:.0f}', ge=f'{real[ie]:.0f}', gm=f'{real[im]:.0f}', n27=f'{np.ceil(por_grupo(acepta_S1(25), acepta_S1(27))):.0f}', n26=f'{np.ceil(por_grupo(acepta_S1(25), acepta_S1(26))):.0f}', n255=f'{np.ceil(por_grupo(acepta_S1(25), acepta_S1(25.5))):.0f}')
xs = list(range(19, 32)); g = pd.DataFrame({'tasa': xs})
V['fig_curvas'] = lineas([('histórico', list(100 * solo_tasa.predict(g)), NA, False), ('experimento', list(100 * curva_exp.predict(g)), AZ, False), ('verdad', [100 * verdad(t) for t in xs], GR, True)], xs, eje_x='tasa ofrecida (%)', cada=2, titulo='Probabilidad de aceptar según la tasa')
