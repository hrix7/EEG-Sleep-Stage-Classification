"""Short EEG-like spectral fixtures; not physiological sleep epochs."""
import math,random
from .common import classify
DESCRIPTION='Five synthetic oscillation classes with training-only standardized spectral centroids. Two-second fixtures are NOT scored sleep stages.'
BANDS=[(1,4),(4,8),(8,12),(12,16),(16,30)]
def features(data):
 if len(data)!=128 or any(type(v) not in (int,float) or not math.isfinite(v) for v in data):raise ValueError('128 finite samples required')
 x=[v-sum(data)/len(data) for v in data];powers=[]
 for lo,hi in BANDS:
  powers.append(sum(abs(sum(v*complex(math.cos(-2*math.pi*k*j/128),math.sin(-2*math.pi*k*j/128)) for j,v in enumerate(x))/128)**2 for k in range(lo*2,hi*2)))
 total=sum(powers);return [v/total if total else 0 for v in powers]
def generate(seed):
 rng=random.Random(seed);rows=[]
 for subject in range(15):
  split=['train','train','train','validation','test'][subject%5]
  for label,f in enumerate([2,6,10,14,22]):
   data=[round(math.sin(2*math.pi*f*i/64+rng.random()*.1)+rng.gauss(0,.5),8) for i in range(128)]
   rows.append({'id':f's{subject}-e{label}','group':f'subject-{subject}','split':split,'label':label,'data':data})
 return rows
def evaluate(rows):return classify(rows,features,5)
