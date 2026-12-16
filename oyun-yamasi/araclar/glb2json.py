import sys,json,struct,base64
d=open(sys.argv[1],'rb').read();l=struct.unpack('<I',d[12:16])[0];j=json.loads(d[20:20+l])
o=20+l;bl=struct.unpack('<I',d[o:o+4])[0];assert d[o+4:o+8]==b'BIN\x00';b=d[o+8:o+8+bl]
j['buffers'][0]['uri']='data:application/octet-stream;base64,'+base64.b64encode(b).decode()
open(sys.argv[2],'w').write(json.dumps(j,ensure_ascii=False,separators=(',',':')))
