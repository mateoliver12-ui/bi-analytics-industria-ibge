from pathlib import Path
import numpy as np, pandas as pd, statsmodels.api as sm
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from plotly.subplots import make_subplots
ROOT=Path(__file__).resolve().parent
DATA=ROOT/'serie_snapshot.csv'
OUT=ROOT/'resultados'; OUT.mkdir(exist_ok=True)
NAMES=['Indústria geral','Transformação','Alimentos']
IDS=[129314,129316,129317]
SOURCE='https://raw.githubusercontent.com/mateoliver12-ui/bi-analytics-industria-ibge/main/data/api_snapshots/20261127T010455230418Z/normalizado.csv'
def load():
    d=pd.read_csv(DATA,parse_dates=['periodo']); assert len(d)==171 and not d.duplicated(['periodo','segmento_id']).any()
    w=d.pivot(index='periodo',columns='segmento_id',values='indice_sa').reindex(columns=IDS); w.columns=NAMES
    assert w.index.equals(pd.date_range('2022-01-01','2026-09-01',freq='MS')) and w.notna().all().all()
    return w

def predict(y,n):
    x=np.arange(len(y)); m=sm.OLS(y,sm.add_constant(x)).fit()
    return m.get_prediction(sm.add_constant(np.arange(len(y),len(y)+n))).summary_frame(alpha=.05).reset_index(drop=True)
def main():
    w=load(); future=pd.date_range('2026-10-01',periods=6,freq='MS'); metrics=[]; hold=[]; forecast=[]; hypotheses=[]
    fig,axs=plt.subplots(3,1,figsize=(12,8),sharex=True,layout='constrained')
    pf=make_subplots(rows=3,cols=1,shared_xaxes=True,subplot_titles=NAMES)
    for i,(name,y) in enumerate(w.items()):
        vals=y.to_numpy(); valid=np.concatenate([vals[k:k+6]-predict(vals[:k],6)['mean'].to_numpy() for k in (33,39,45)])
        h=predict(vals[:51],6); f=predict(vals,6); actual=vals[51:]; error=actual-h['mean'].to_numpy(); covered=(actual>=h.obs_ci_lower)&(actual<=h.obs_ci_upper); naive=np.mean(abs(actual-vals[50]))
        q2=y.iloc[51:54].mean(); q3=y.iloc[54:57].mean(); change=100*(q3/q2-1)
        metrics.append(dict(recorte=name,mae_validacao=np.mean(abs(valid)),mae_holdout=np.mean(abs(error)),rmse_holdout=np.sqrt(np.mean(error**2)),mape_holdout=np.mean(abs(error/actual))*100,cobertura=int(covered.sum()),mae_naive=naive,variacao_q3_q2=change))
        for j,date in enumerate(y.index[51:]): hold.append(dict(recorte=name,periodo=date,real=actual[j],previsto=h['mean'][j],inferior=h.obs_ci_lower[j],superior=h.obs_ci_upper[j],coberto=bool(covered[j])))
        for j,date in enumerate(future): forecast.append(dict(recorte=name,periodo=date,previsto=f['mean'][j],inferior=f.obs_ci_lower[j],superior=f.obs_ci_upper[j]))
        ax=axs[i]; ax.plot(y.index,y,color='#245b89',label='Histórico'); ax.plot(future,f['mean'],color='#00857e',marker='o',label='Previsão'); ax.fill_between(future,f.obs_ci_lower.to_numpy(),f.obs_ci_upper.to_numpy(),color='#00857e',alpha=.18,label='IP 95%'); ax.axvline(y.index[-1],color='#888',ls=':'); ax.set_title(name,loc='left',fontweight='bold'); ax.grid(alpha=.2); ax.set_ylabel('Índice SA');
        pf.add_trace(go.Scatter(x=y.index,y=y,name='Histórico',line_color='#245b89',showlegend=i==0),row=i+1,col=1)
        pf.add_trace(go.Scatter(x=future,y=f.obs_ci_lower,line=dict(width=0),showlegend=False,hoverinfo='skip'),row=i+1,col=1)
        pf.add_trace(go.Scatter(x=future,y=f.obs_ci_upper,fill='tonexty',fillcolor='rgba(0,133,126,.18)',line=dict(width=0),name='IP 95%',showlegend=i==0),row=i+1,col=1)
        pf.add_trace(go.Scatter(x=future,y=f['mean'],name='Previsão',mode='lines+markers',line_color='#00857e',showlegend=i==0),row=i+1,col=1)
    axs[0].legend(loc='upper left',ncol=3,fontsize=9); fig.savefig(OUT/'previsao.png',dpi=170); plt.close(fig)
    m=pd.DataFrame(metrics); h=pd.DataFrame(hold); f=pd.DataFrame(forecast)
    for name,df in [('metricas',m),('holdout',h),('previsao',f)]: df.to_csv(OUT/(name+'.csv'),index=False)
    fig,axs=plt.subplots(3,1,figsize=(12,7.2),sharex=True,layout='constrained')
    for ax,(name,g) in zip(axs,h.groupby('recorte',sort=False)):
        ax.plot(g.periodo,g.real,'o-',color='#245b89',label='Real'); ax.plot(g.periodo,g.previsto,'o--',color='#00857e',label='Previsto'); ax.fill_between(g.periodo,g.inferior.to_numpy(),g.superior.to_numpy(),color='#00857e',alpha=.18,label='IP 95%'); ax.set_title(name,loc='left',fontweight='bold'); ax.grid(alpha=.2); ax.set_ylabel('Índice SA')
    axs[0].legend(ncol=3,fontsize=9); fig.savefig(OUT/'holdout.png',dpi=170); plt.close(fig)
    pf.update_layout(title='PIM-PF | Regressão linear — corte setembro de 2026',height=900,template='plotly_white'); pf.write_html(OUT/'previsao_revisada.html',include_plotlyjs=True)
    html_path=OUT/'previsao_revisada.html'; html=html_path.read_text(encoding='utf-8')
    summary='<section style="font:16px Arial;padding:18px;color:#173650"><h2>Holdout e limites do cenário</h2><p>Treino até mar/2026; teste abr–set/2026. Regressão linear não supera o naive de último valor. Cobertura nominal de 95% não equivale a cobertura garantida.</p>'+m.to_html(index=False,float_format=lambda x:f'{x:.3f}')+'<p>H1: transformação recua mais que geral (Q3/Q2), diferença pequena. H2: alimentos recua menos que transformação. H3: superioridade ao naive não sustentada. Alimentos é recorte ilustrativo; não representa a demanda do cliente.</p></section>'
    html_path.write_text(html.replace('</body>',summary+'</body>'),encoding='utf-8')
    print(m.to_string(index=False)); print(f.groupby('recorte',sort=False).tail(1).to_string(index=False)); print(h.to_string(index=False))
if __name__=='__main__': main()
