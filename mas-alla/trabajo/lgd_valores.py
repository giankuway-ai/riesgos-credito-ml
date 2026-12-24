AZ, NA, MO, GR, VE = '#1d4ed8', '#c2410c', '#7e22ce', '#4b505c', '#15803d'
pc = lambda v, k=1: f'{100 * v:.{k}f}%'
V.update(cero=pc((d.lgd == 0).mean()), media=pc(d.lgd.mean()), minimo=pc(lineal.predict(d).min()), r2=pc(lineal.rsquared), obs=pc(val.lgd.mean()), verdad=pc(val.real.mean()))
v2 = cuanto.predict(c); p2 = pierde.predict(c); l2 = dos_partes(c)
V.update(p_si=pc(p2.iloc[0]), p_no=pc(p2.iloc[1]), sev=pc(v2.iloc[0]), l_si=pc(l2.iloc[0]), l_no=pc(l2.iloc[1]), veces=f'{l2.iloc[1]/l2.iloc[0]:.1f}', r_obs=f"{100*r.loc['dos partes'].iloc[0]:.1f}", r_ver=f"{100*r.loc['dos partes'].iloc[1]:.1f}", r_pro=f"{100*r.loc['promedio'].iloc[1]:.1f}")
xs = list(range(20, 111, 5)); g = pd.DataFrame({'ltv': [x / 100 for x in xs], 'formal': 1})
V['fig_curvas'] = lineas([('lineal', list(100 * lineal.predict(g)), NA, False), ('dos partes', list(100 * dos_partes(g)), AZ, False),
    ('verdad', list(100 * (1 - 1 / (1 + np.exp(-0.5))) * severidad(g.ltv)), GR, True)], xs, eje_x='LTV (%), clientes con ingreso formal', cada=20, titulo='LGD esperada según el LTV') if lineal.predict(g).min() >= 0 else lineas([('lineal', list(100 * lineal.predict(g).clip(lower=0)), NA, False), ('dos partes', list(100 * dos_partes(g)), AZ, False),
    ('verdad', list(100 * (1 - 1 / (1 + np.exp(-0.5))) * severidad(g.ltv)), GR, True)], xs, eje_x='LTV (%), clientes con ingreso formal', cada=20, titulo='LGD esperada según el LTV; la lineal, por debajo de 0, se dibuja en 0')
h = [int((d.lgd == 0).sum())] + [int(((d.lgd > a / 10) & (d.lgd <= (a + 1) / 10)).sum()) for a in range(10)]
f = '<svg viewBox="0 0 640 250" role="img" font-family="system-ui,sans-serif" font-size="13"><title>Cuántos créditos hay en cada tramo de LGD: más de la mitad pierde cero</title>'
for i, k in enumerate(h):
    a = 180 * k / max(h); x = 20 + 55 * i
    f += f'<rect x="{x}" y="{205-a:.1f}" width="46" height="{a:.1f}" rx="3" fill="{NA if i == 0 else AZ}"/><text x="{x+23}" y="{199-a:.1f}" text-anchor="middle" fill="#4b505c">{k}</text><text x="{x+23}" y="222" text-anchor="middle" fill="#6a6f7c" font-size="12">{"cero" if i == 0 else f"{10*(i-1)}-{10*i}"}</text>'
V['fig_hist'] = f + '<text x="320" y="244" text-anchor="middle" fill="#6a6f7c">LGD (%)</text></svg>'
