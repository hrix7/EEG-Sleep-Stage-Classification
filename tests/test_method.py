import unittest,math,copy
from src.method import *
class MethodTests(unittest.TestCase):
 def test_spectral_oracle(self):
  x=[math.sin(2*math.pi*10*i/64) for i in range(128)];p=features(x);self.assertAlmostEqual(p[2],1);self.assertAlmostEqual(sum(p),1)
 def test_invalid(self):
  with self.assertRaises(ValueError):features([float('nan')]*128)
