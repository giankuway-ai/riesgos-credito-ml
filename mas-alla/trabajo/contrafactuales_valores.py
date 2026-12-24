AZ, NA, MO, GR, VE = '#1d4ed8', '#c2410c', '#7e22ce', '#4b505c', '#15803d'
pc = lambda v, k=1: f'{100 * v:.{k}f}%'
f1 = cf.iloc[0]
V.update(hoy=pc(PD(cliente.to_frame().T)[0]), n_cf=len(cf), at1=f'{f1.atraso:.0f}', cu1=f'{100*f1.cuota_ing:.0f}%', pd1=pc(f1.PD), solo_cu=f'{100*solo_cuota.cuota_ing:.0f}%', solo_at=f'{solo_atraso.atraso:.0f}', **{f'm{int(100 * m)}': f'{100 * v:.0f}%' for m, v in aguanta.items()})
def par(c_): x = g.assign(**c_); return pc(PD(x).mean()), pc(pd_real(x, ap).mean())
for k, c_ in (('n', {}), ('b', {'bancos': 1}), ('a', {'atraso': 0}), ('c', {'cuota_ing': .24})): V['m_' + k], V['r_' + k] = par(c_)
xs = list(range(10, 41, 2)); cur = lambda a: list(100 * PD(pd.DataFrame({'bancos': 4, 'atraso': a, 'cuota_ing': [x / 100 for x in xs], 'edad': 34})))
V['fig_pd'] = lineas([('atraso 25 días', cur(25), NA, False), ('atraso 10 días', cur(10), MO, False), ('sin atraso', cur(0), AZ, False), ('corte: 8%', [8] * len(xs), GR, True)], xs, eje_x='cuota entre ingreso (%)', cada=10, titulo='PD del cliente según la cuota y el atraso')
