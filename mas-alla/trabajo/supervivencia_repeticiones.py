"""Repite la simulación con 20 semillas: comprueba que el método recupera los valores verdaderos.
Uso, desde la raíz: uv run --with lifelines,statsmodels python mas-alla/trabajo/supervivencia_repeticiones.py
"""
import io,contextlib,numpy as np
from concurrent.futures import ProcessPoolExecutor
src=open("mas-alla/supervivencia.py").read().split('# %% ')
b={s.split('\n')[0]:s.split('\n',1)[1] for s in src[1:]}
def una(k):
    g={}
    with contextlib.redirect_stdout(io.StringIO()):
        for n in ('km','datos','ingenuos','persona_mes','logistica','cox','curvas'):
            exec(b[n].replace('default_rng(2026)',f'default_rng({k})'),g)
    ht=1/(1+np.exp(-(g['base']+(4*(g['dos'].cuota_ing-.3)+g['dos'].atraso+.5*g['dos'].nuevo).to_numpy()[:,None])))
    v=g['h_real'][g['prueba']]; m=1-(1-g['curva'](g['d'].loc[g['prueba']])[:,:24]).prod(1); r=1-(1-v[:,:24]).prod(1)
    return [*g['modelo'].params[-3:],*g['cox'].params_, g['real'],1-g['km'].S[24],m.mean(),r.mean(),*(1-g['S'][:,-1]),*(1-(1-ht).prod(1))]
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e: R=np.array(list(e.map(una,range(1,21))))
    for n,m,s in zip('log_cuota log_atraso log_nuevo cox_c cox_a cox_n real24 km24 mod24 real24p A36 B36 A36v B36v'.split(),R.mean(0),R.std(0)): print(f'{n:10s} {m:.4f} ee={s/20**.5:.4f} de={s:.4f}')
