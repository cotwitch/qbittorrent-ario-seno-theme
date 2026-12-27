"""Create sample torrents plus partly complete data, no real content."""
import hashlib,os,sys
def b(x):
    if isinstance(x,int): return b'i%de'%x
    if isinstance(x,bytes): return b'%d:'%len(x)+x
    if isinstance(x,str): return b(x.encode())
    if isinstance(x,list): return b'l'+b''.join(map(b,x))+b'e'
    return b'd'+b''.join(b(k)+b(v) for k,v in sorted(x.items()))+b'e'
out=sys.argv[1]; os.makedirs(out+'/torrents',exist_ok=True); os.makedirs(out+'/data',exist_ok=True)
P=65536
for name,mb,done in [('Ubuntu Desktop 26.04 Sample.iso',12,.64),('Internet Archive Collection.zip',12,1),('Fedora Workstation Sample.iso',8,0),('Blender Open Movie.mkv',10,1),('Field Recordings 2024.flac',6,.31),('Public Domain Books.epub',2,.87)]:
    n=mb*16; pcs=[hashlib.sha256(f'{name}{i}'.encode()).digest()*2048 for i in range(n)]
    info={'name':name,'piece length':P,'length':n*P,'pieces':b''.join(hashlib.sha1(p).digest() for p in pcs)}
    open(f'{out}/torrents/{name}.torrent','wb').write(b({'announce':'http://127.0.0.1:9/announce','info':info,'created by':'theme demo'}))
    if done:
        k=round(n*done)
        with open(f'{out}/data/{name}','wb') as f:
            for i,p in enumerate(pcs): f.write(p if i<k else bytes(P))
