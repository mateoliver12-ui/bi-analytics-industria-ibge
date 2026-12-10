"""Substitui só a seção preditiva do painel original, preservando as outras cinco."""
import argparse,re,shutil
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parent

def update(path):
    original=path.read_text(encoding='utf-8')
    pattern=r'<section id="p6">.*?</section>'
    assert len(re.findall(pattern,original,flags=re.S))==1,'Seção p6 ausente ou duplicada; não foi feita alteração.'
    src=(ROOT/'resultados/previsao_revisada.html').read_text(encoding='utf-8')
    # HTML autônomo em iframe local, sem duplicar biblioteca Plotly do painel.
    target=path.parent/'previsao_revisada.html'; shutil.copy2(ROOT/'resultados/previsao_revisada.html',target)
    section='<section id="p6"><h2>06 | Regressão linear por recorte — revisão</h2><p>Projeção exploratória; holdout abr–set/2026. O modelo não supera o naive de último valor. Intervalos nominais de 95%.</p><iframe title="Previsão revisada" src="previsao_revisada.html" style="width:100%;height:1320px;border:0" loading="lazy"></iframe></section>'
    new=re.sub(pattern,lambda _:section,original,flags=re.S)
    new=new.replace('H1 mensal:', 'V1 mensal:').replace('· H2:', '· V2:').replace('· H3 SQL/CSV:', '· V3 SQL/CSV:')
    backup=path.with_suffix('.html.bak');
    if not backup.exists(): backup.write_text(original,encoding='utf-8')
    path.write_text(new,encoding='utf-8'); shutil.copy2(ROOT/'resultados/previsao.png',path.parent/'06_previsao.png')
    print('Painel revisado:',path,'| backup local:',backup)
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('painel',type=Path); update(ap.parse_args().painel)
