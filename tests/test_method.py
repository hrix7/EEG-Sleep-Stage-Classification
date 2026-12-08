import unittest,math,copy
from src.method import *
class MethodTests(unittest.TestCase):
 def test_spectral_oracle(self):
  x=[math.sin(2*math.pi*10*i/64) for i in range(128)];p=features(x);self.assertAlmostEqual(p[2],1);self.assertAlmostEqual(sum(p),1)
 def test_invalid(self):
  with self.assertRaises(ValueError):features([float('nan')]*128)

class SerializationTests(unittest.TestCase):
 def test_display_precision_is_explicit_and_nonfinite_rejected(self):
  from src.common import canonical
  self.assertEqual(canonical([1.2345678901234]),canonical([math.nextafter(1.2345678901234,2)]))
  self.assertNotEqual(canonical([1.23456789]),canonical([1.23456889]))
  with self.assertRaises(ValueError):canonical([float('nan')])
