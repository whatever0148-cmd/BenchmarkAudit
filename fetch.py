from pathlib import Path
from urllib.request import urlopen
from hashlib import sha256
Path('data').mkdir(exist_ok=True)
for file,name,h in [('raw.zip','raw.zip','4b0283f9b2ae72a616eeb4a2a38474cc2a238eb041bfb8df5ead3a8a47f35aa3'),('counts.npy','counts.npy','9b36b4550349af56c79083356312eb4af856cc5fd3caf1f669d40b9d0bbb69ff')]:
    path=Path('data')/file
    data=path.read_bytes() if path.exists() else urlopen('https://raw.githubusercontent.com/jcpeterson/cifar-10h/master/data/cifar10h-'+name,timeout=90).read()
    if sha256(data).hexdigest()!=h: raise ValueError('Data digest changed. Check source before continuing.')
    if not path.exists(): path.write_bytes(data)
