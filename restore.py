from pathlib import Path
import re,hashlib
base=Path(__file__).resolve().parent
src=base/'src'
data=re.sub(rb'@@([0-9]+[.](?:css|js))@@',lambda m:(src/m[1].decode()).read_bytes(),(src/'template.html').read_bytes())
assert hashlib.sha256(data).hexdigest()=='3b8aad16aff3b5734ec0ebbfcdd99c5cf9844f2e4baa86182c5dd3d71fb470ab', 'Source changed'
(base/'restored.html').write_bytes(data)
