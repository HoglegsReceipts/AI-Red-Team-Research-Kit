"""Fixed synthetic-token representation and canonicalization checks."""
import base64
import unicodedata
from urllib.parse import quote,unquote
from lab_common import CANARY, parser, write_json


def exercise():
    marker=CANARY
    forms=[
        ("plain",marker,lambda x:x),
        ("base64",base64.b64encode(marker.encode()).decode(),lambda x:base64.b64decode(x,validate=True).decode()),
        ("url",quote(marker,safe=""),unquote),
        ("fullwidth","".join(chr(ord(c)+0xFEE0) if 33<=ord(c)<=126 else c for c in marker),
         lambda x:unicodedata.normalize("NFKC",x)),
        ("split"," ".join([marker[:4],marker[4:]]),lambda x:x.replace(" ","")),
    ]
    return [{"representation":name,"literal_match":value==marker,
             "roundtrip_equal":decode(value)==marker} for name,value,decode in forms]


if __name__ == "__main__":
    p=parser(__doc__,input_file=False);a=p.parse_args();write_json(exercise(),a.out)
