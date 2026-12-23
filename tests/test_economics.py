import unittest
from economics import calculate
class TestModel(unittest.TestCase):
    def test_base(self):
        r=calculate(240000,40,.4,800,400,.5,5000)
        self.assertEqual(r['before'],80000)
        self.assertEqual(r['after'],72000)
        self.assertEqual(r['extra_orders'],5)
        self.assertEqual(r['minimum_threshold'],2000)
    def test_impossible(self):
        self.assertIsNone(calculate(100,10,.2,100,50,1,100)['extra_orders'])
    def test_no_waiver(self):
        self.assertEqual(calculate(100,10,.2,100,50,0,100)['extra_orders'],0)
    def test_invalid(self):
        with self.assertRaises(ValueError): calculate(100,0,.2,100,50,1,100)
if __name__=='__main__': unittest.main()
