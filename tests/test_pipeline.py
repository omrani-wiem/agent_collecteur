import unittest
from unittest.mock import patch

import risk_score_pipeline


class PipelineTests(unittest.TestCase):
    def test_georisques_uses_rapport_risque_and_not_ppr(self):
        with patch("risk_score_pipeline.get_resultats_rapport_risque", create=True, return_value={"risques": [{"code": "test"}]}) as mock_report:
            with patch("risk_score_pipeline._get_georisques", return_value=[]):
                result = risk_score_pipeline.get_risques_georisques(47.21497, -1.55150, "44109")

        self.assertIn("rapport_risque", result)
        self.assertNotIn("ppr", result)
        self.assertEqual(result["rapport_risque"], {"risques": [{"code": "test"}]})
        mock_report.assert_called_once_with(47.21497, -1.55150)

    def test_hubeau_hydrometrie_and_rivers_are_stubbed(self):
        result = risk_score_pipeline.get_hubeau_hydrometrie(47.21497, -1.55150)
        self.assertEqual(result["stations_hydrometrie"], [])
        self.assertIn("TODO", result["source_status"])

        quality_result = risk_score_pipeline.get_hubeau_qualite_eaux("44109")
        self.assertEqual(quality_result["qualite_eaux_superficielles"], [])
        self.assertIn("TODO", quality_result["source_status"])


if __name__ == "__main__":
    unittest.main()
