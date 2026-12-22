import os
NUM=[str(i).encode() for i in range(1000)]
def main():
    inp=os.environ.get("MAKEFUN_INPUT_DIR","/input")
    out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
    name=os.listdir(inp)[0]
    with open(os.path.join(inp,name),"rb") as f:
        s=f.read().rstrip(b"\r\n")
    buf=bytearray();ap=buf.append;ex=buf.extend
    prev=s[0];cnt=1
    for c in s[1:]:
        if c==prev:
            cnt+=1
        else:
            ap(prev);ex(NUM[cnt] if cnt<1000 else str(cnt).encode());prev=c;cnt=1
    ap(prev);ex(NUM[cnt] if cnt<1000 else str(cnt).encode());ap(10)
    os.makedirs(out,exist_ok=True)
    with open(os.path.join(out,name[:-3]+".out" if name.endswith(".in") else name+".out"),"wb") as f:
        f.write(buf)
main()
