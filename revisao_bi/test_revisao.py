import unittest,tempfile
from pathlib import Path
import numpy as np
from analytics_revisao import load,predict
from publicar_revisao import update
class RevisionTests(unittest.TestCase):
 def test_source(self):
  w=load(); self.assertEqual(w.shape,(57,3)); self.assertAlmostEqual(w.iloc[-1,0],102.13833)
 def test_reproduction(self):
  y=load().iloc[:,0].to_numpy(); h=predict(y[:51],6); f=predict(y,6)
  self.assertAlmostEqual(float(np.mean(abs(y[51:]-h['mean']))),1.849469,places=5); self.assertAlmostEqual(f['mean'].iloc[-1],105.735831,places=5)
  self.assertTrue((f.obs_ci_lower<f['mean']).all() and (f['mean']<f.obs_ci_upper).all())
 def test_patch(self):
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/'painel.html'; p.write_text('<section id="p5">H1 mensal: 152/152 · H2: 128 · H3 SQL/CSV: 741.</section><section id="p6">ARIMA</section>',encoding='utf-8'); update(p); s=p.read_text(); self.assertIn('V3 SQL/CSV',s); self.assertIn('previsao_revisada.html',s); self.assertNotIn('ARIMA',s)
if __name__=='__main__':unittest.main()
