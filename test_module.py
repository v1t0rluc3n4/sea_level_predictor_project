import unittest
import sea_level_predictor
import matplotlib as mpl

class SeaLevelTestCase(unittest.TestCase):
    def test_plot_return(self):
        ax = sea_level_predictor.draw_plot()
        self.assertIsInstance(ax, mpl.axes.Axes)

    def test_labels_and_title(self):
        ax = sea_level_predictor.draw_plot()
        self.assertEqual(ax.get_xlabel(), "Year")
        self.assertEqual(ax.get_ylabel(), "Sea Level (inches)")
        self.assertEqual(ax.get_title(), "Rise in Sea Level")

if __name__ == "__main__":
    unittest.main()
