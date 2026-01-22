import unittest
from pathlib import Path
from myproject.config_loader import load_config

class TestConfigLoader(unittest.TestCase):
    def test_load_config(self):
        cfg = load_config(Path("configs/config_a.yml"))
        self.assertIn("name", cfg)
        self.assertEqual(cfg["name"], "Alice")
