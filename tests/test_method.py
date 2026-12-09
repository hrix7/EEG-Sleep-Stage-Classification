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

class TrainingDomainTests(unittest.TestCase):
 def test_reject_alias_and_out_of_range_training_labels_before_feature_extraction(self):
  from src.common import fit
  for label in [True,False,0.0,1.0,-1,2,None,'1']:
   rows=[{'split':'train','data':[0.],'label':0},{'split':'train','data':[2.],'label':1},{'split':'train','data':[4.],'label':label}]
   called=[]
   with self.assertRaisesRegex(ValueError,'Training labels'):fit(rows,lambda d:called.append(d) or d,2)
   self.assertEqual(called,[])
 def test_reject_invalid_class_count_and_feature_types(self):
  from src.common import fit
  rows=[{'split':'train','data':[0.],'label':0},{'split':'train','data':[2.],'label':1}]
  for k in [True,False,1,2.0,'2']:
   with self.assertRaises(ValueError):fit(rows,lambda d:d,k)
  for feature in [[True],['1'],[None],[float('inf')],[float('nan')]]:
   with self.assertRaises(ValueError):fit(rows,lambda d:feature,2)
 def test_hand_calculated_integer_centroids_and_holdout_independence(self):
  from src.common import fit
  rows=[{'split':'train','data':[0.],'label':0},{'split':'train','data':[2.],'label':1},{'split':'test','data':[100.],'label':True}]
  model=fit(rows,lambda d:d,2);self.assertEqual(model['mean'],[1.]);self.assertEqual(model['centers'],[[-1.],[1.]])
