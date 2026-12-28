import unittest

import app_server


class TestAppServer(unittest.TestCase):
    def test_pdate_accepts_supported_formats_and_rejects_invalid_dates(self):
        expected = app_server.pdate('2026-12-28')

        self.assertEqual(app_server.pdate('28/12/2026'), expected)
        self.assertEqual(app_server.pdate('28/12/26'), expected)
        self.assertIsNone(app_server.pdate('not a date'))
        self.assertIsNone(app_server.pdate('31/02/2026'))

    def test_team_names_are_normalized_and_aliases_are_resolved(self):
        self.assertEqual(app_server.simple('Paris Saint-Germain FC'), 'paris saint germain')
        self.assertEqual(app_server.nom_connu('Paris Saint-Germain', ['Paris SG']), 'Paris SG')

    def test_ratio_mt_uses_available_league_results(self):
        rows = [{'FTHG': '2', 'FTAG': '1', 'HTHG': '1', 'HTAG': '0'}]

        self.assertAlmostEqual(app_server.ratio_mt(rows, 'A', 'B'), 5.5 / 13)
        self.assertEqual(app_server.ratio_mt([], 'A', 'B'), 0.45)

    def test_calcul_returns_valid_probabilities(self):
        result = app_server.calcul((1.4, 1.1, {}), 'A', 'B', False, 0.45)

        self.assertRegex(result['score'], r'^\d+-\d+$')
        for market in ('exact', 'draw', 'btts', 'mt1', 'mt2', 'egal'):
            self.assertGreaterEqual(result[market], 0)
            self.assertLessEqual(result[market], 1)
        self.assertAlmostEqual(result['mt1'] + result['mt2'] + result['egal'], 1)


if __name__ == '__main__':
    unittest.main()
