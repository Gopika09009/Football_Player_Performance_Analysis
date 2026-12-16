import unittest
import json
from pathlib import Path
from analytics import load_data, filtered, summary, player_totals

class AnalyticsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df=load_data(Path(__file__).parent/'data'/'football_real_raw_dataset.csv')

    def test_original_kpis(self):
        result=summary(self.df)
        self.assertEqual(result['kpis']['records'],34815)
        self.assertEqual(result['kpis']['players'],10541)
        self.assertEqual(result['kpis']['goals'],59714)
        self.assertEqual(result['kpis']['assists'],41736)
        self.assertEqual(result['top']['goals'][0]['player_name'],'Robert Lewandowski')
        json.dumps(result,allow_nan=False)

    def test_filters(self):
        d=filtered(self.df,{'league':'Premier League','season':'2022/23'})
        self.assertGreater(len(d),0)
        self.assertTrue((d.league=='Premier League').all())
        self.assertTrue((d.season=='2022/23').all())
        self.assertEqual(summary(d)['kpis']['goals'],int(d.goals.sum()))

    def test_empty(self):
        result=summary(filtered(self.df,{'league':'not in dataset'}))
        self.assertEqual(result['kpis']['records'],0)
        json.dumps(result,allow_nan=False)

    def test_player_metrics(self):
        p=player_totals(self.df)
        self.assertEqual(len(p),10541)
        self.assertEqual(int(p.contributions.sum()),59714+41736)

    def test_invalid(self):
        from io import StringIO
        with self.assertRaises(ValueError):
            load_data(StringIO('player_name,goals\nTest,5'))

if __name__=='__main__': unittest.main()
