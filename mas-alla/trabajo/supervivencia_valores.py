# Cifras y figuras del texto. Se ejecuta después de supervivencia.py, con sus mismas variables.
pc = lambda v, k=1: f'{100 * v:.{k}f}%'
V.update(n=f'{n:,}'.replace(',', ' '), vistos=f'{int(d.cayo.sum()):,}'.replace(',', ' '), censura=pc((1 - d.cayo).mean()), real=pc(real), todos=pc(todos), cerr=pc(solo_cerrados), km=pc(1 - km.S[H]))
V.update(filas=f'{len(largo):,}'.replace(',', ' '), entrena=f'{len(entrena):,}'.replace(',', ' '))
b = modelo.params
V.update(b_cuota=f'{b.cuota_ing:.2f}', or_10=f'{np.exp(b.cuota_ing / 10):.2f}', or_5=f'{np.exp(b.cuota_ing / 20):.2f}', or_atraso=f'{np.exp(b.atraso):.2f}', lejos=f'{(4 - b.cuota_ing) / modelo.bse.cuota_ing:.1f}')
e12, ev = perdida[:, :12].sum(1), perdida.sum(1)
V.update(A12=pc(1 - S[0, 11]), Av=pc(1 - S[0, -1]), B12=pc(1 - S[1, 11]), Bv=pc(1 - S[1, -1]), eA12=f'{e12[0]:.0f}', eAv=f'{ev[0]:.0f}', eB12=f'{e12[1]:.0f}', eBv=f'{ev[1]:.0f}', rA=f'{ev[0]/e12[0]:.2f}', rB=f'{ev[1]/e12[1]:.2f}', cuota=f'{cuota:.2f}')
V.update(c=f'{concordance_index(val.mes, -pd24, val.cayo):.2f}', pura=pc(1 - sale.S.iloc[-1]), llega=pc((sale.hazard * sigue).sum()))

# ejercicio: la misma cartera, con cancelación de 3 % al mes
def con_cancelacion(p):
    r = np.random.default_rng(7); u = r.random((n, plazo)) < p
    tc = np.where(u.any(1), u.argmax(1) + 1, 999); m = np.minimum.reduce([t_default, tc, visible])
    a = kaplan_meier(m, (t_default <= np.minimum(tc, visible)).astype(int)); q = kaplan_meier(m, ((tc < t_default) & (tc <= visible)).astype(int)).hazard
    return 1 - a.S.iloc[-1], (a.hazard * ((1 - a.hazard) * (1 - q)).cumprod().shift(fill_value=1)).sum()
V['pura3'], V['llega3'] = map(pc, con_cancelacion(.03))

AZ, NA, MO, GR = '#1d4ed8', '#c2410c', '#7e22ce', '#4b505c'
xs = list(range(1, 37))
V['fig_curvas'] = lineas([
    ('botar los no cerrados', [100 * ((d.cayo == 1) & (d.mes <= t)).sum() / ((d.mes >= t) | (d.cayo == 1)).sum() for t in xs], MO, False),
    ('contarlos como buenos', [100 * ((d.cayo == 1) & (d.mes <= t)).mean() for t in xs], NA, False),
    ('Kaplan-Meier', [100 * (1 - km.S[t]) for t in xs], AZ, False),
    ('verdad', [100 * (1 - (1 - h_real[:, :t]).prod(axis=1)).mean() for t in xs], GR, True)], xs, titulo='PD acumulada por mes según cada forma de contar')
V['fig_marginal'] = lineas([('cliente A', list(100 * marginal[0]), AZ, False), ('cliente B', list(100 * marginal[1]), NA, False)], xs, titulo='PD marginal mes a mes de los clientes A y B')

# los diez créditos del ejemplo a mano
m10, c10 = [2, 3, 4, 4, 5, 6, 7, 8, 8, 8], [1, 0, 1, 0, 1, 0, 1, 0, 0, 0]
f = '<svg viewBox="0 0 640 290" role="img" font-family="system-ui,sans-serif" font-size="13"><title>Diez créditos: cuatro caen y seis se dejan de ver sin haber caído</title>'
f += ''.join(f'<path d="M{70+55*k},10V236" stroke="#e5e1d6"/><text x="{70+55*k}" y="254" text-anchor="middle" fill="#6a6f7c">{k}</text>' for k in range(9))
for i, (m, c) in enumerate(zip(m10, c10)):
    y, x, col = 22 + 22 * i, 70 + 55 * m, NA if c else AZ
    f += f'<text x="58" y="{y+4}" text-anchor="end" fill="#4b505c">{i+1}</text><path d="M70,{y}H{x}" stroke="{col}" stroke-width="3"/><circle cx="{x}" cy="{y}" r="6" fill="{col if c else "#fff"}" stroke="{col}" stroke-width="2.5"/>'
V['fig_diez'] = f + f'<text x="290" y="272" text-anchor="middle" fill="#6a6f7c">meses desde el desembolso</text><circle cx="530" cy="60" r="6" fill="{NA}"/><text x="544" y="64" fill="{NA}" font-weight="600">cayó</text><circle cx="530" cy="84" r="6" fill="#fff" stroke="{AZ}" stroke-width="2.5"/><text x="544" y="88" fill="{AZ}" font-weight="600">censurado</text></svg>'
