import unittest
import os
from sea_level_predictor import draw_plot

class TestSeaLevelPlot(unittest.TestCase):
    def test_plot_created(self):
        draw_plot()
        self.assertTrue(os.path.exists("sea_level_plot.png"))

if __name__ == "__main__":
    unittest.main()
