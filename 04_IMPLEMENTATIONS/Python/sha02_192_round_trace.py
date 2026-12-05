#!/usr/bin/env python3
"""Generate a reproducible 192-round SHA-256d trace for Bitcoin Genesis."""
from __future__ import annotations
import argparse, csv, gzip, hashlib, json, struct
from pathlib import Path
from sha02_genesis_reference import EXPECTED_C1, EXPECTED_C2, EXPECTED_C3, EXPECTED_DISPLAY_HASH, SHA256_IV, SHA256_K, genesis_header
MASK32=0xffffffff

def rotr(x,n): return ((x>>n)|(x<<(32-n)))&MASK32

def pad(message):
    data=bytearray(message); bitlen=len(data)*8; data.append(0x80)
    while len(data)%64 != 56: data.append(0)
    data.extend(bitlen.to_bytes(8,'big'))
    return [bytes(data[i:i+64]) for i in range(0,len(data),64)]

def hx(x): return f'{x&MASK32:08x}'
def state_hex(s): return ''.join(hx(x) for x in s)

def compress(initial,block,sha_pass,role,block_index,offset):
    w=list(struct.unpack('>16I',block))+[0]*48
    for i in range(16,64):
        x=w[i-15]; s0=rotr(x,7)^rotr(x,18)^(x>>3)
        y=w[i-2]; s1=rotr(y,17)^rotr(y,19)^(y>>10)
        w[i]=(w[i-16]+s0+w[i-7]+s1)&MASK32
    a,b,c,d,e,f,g,h=initial; rows=[]
    for r in range(64):
        before=(a,b,c,d,e,f,g,h)
        big1=rotr(e,6)^rotr(e,11)^rotr(e,25); ch=(e&f)^((~e)&g)
        t1=(h+big1+ch+SHA256_K[r]+w[r])&MASK32
        big0=rotr(a,2)^rotr(a,13)^rotr(a,22); maj=(a&b)^(a&c)^(b&c)
        t2=(big0+maj)&MASK32
        a,b,c,d,e,f,g,h=(t1+t2)&MASK32,a,b,c,(d+t1)&MASK32,e,f,g
        rows.append({'global_round':offset+r,'sha_pass':sha_pass,'block_role':role,'block_index_in_pass':block_index,'round_in_block':r,'K':hx(SHA256_K[r]),'W':hx(w[r]),'T1':hx(t1),'T2':hx(t2),'state_before':state_hex(before),'state_after':state_hex((a,b,c,d,e,f,g,h))})
    out=tuple((x+y)&MASK32 for x,y in zip(initial,(a,b,c,d,e,f,g,h)))
    return out,rows

def generate():
    header=genesis_header(); first=pad(header); second=pad(hashlib.sha256(header).digest())
    if len(header)!=80 or len(first)!=2 or len(second)!=1:
        raise AssertionError('Expected 80-byte header -> 2 blocks -> 1 second-hash block')
    rows=[]; summaries=[]; state=tuple(SHA256_IV); roles=('sha256_header_data','sha256_header_padding'); c1=''
    for i,block in enumerate(first):
        initial=state; state,r=compress(state,block,'first_sha256',roles[i],i,len(rows)); rows.extend(r)
        summaries.append({'global_block':len(summaries),'sha_pass':'first_sha256','block_role':roles[i],'block_hex':block.hex(),'initial_state':state_hex(initial),'output_state':state_hex(state),'first_global_round':len(rows)-64,'last_global_round':len(rows)-1})
        if i==0: c1=state_hex(state)
    c2=bytes.fromhex(state_hex(state))
    if c2.hex()!=hashlib.sha256(header).hexdigest(): raise AssertionError('first SHA-256 mismatch')
    block=second[0]; initial=tuple(SHA256_IV); state,r=compress(initial,block,'second_sha256','sha256_digest_padding',0,len(rows)); rows.extend(r)
    summaries.append({'global_block':len(summaries),'sha_pass':'second_sha256','block_role':'sha256_digest_padding','block_hex':block.hex(),'initial_state':state_hex(initial),'output_state':state_hex(state),'first_global_round':len(rows)-64,'last_global_round':len(rows)-1})
    c3=bytes.fromhex(state_hex(state)); display=c3[::-1].hex()
    if len(rows)!=192 or c1!=EXPECTED_C1 or c2.hex()!=EXPECTED_C2 or c3.hex()!=EXPECTED_C3 or display!=EXPECTED_DISPLAY_HASH or hashlib.sha256(c2).digest()!=c3:
        raise AssertionError('192-round reference check failed')
    return header,rows,summaries,c1,c2.hex(),c3.hex(),display

def write_trace(outdir:Path):
    outdir.mkdir(parents=True,exist_ok=True); header,rows,blocks,c1,c2,c3,display=generate()
    csv_path=outdir/'SHA02_GENESIS_192_ROUND_TRACE.csv'
    fields=['global_round','sha_pass','block_role','block_index_in_pass','round_in_block','K','W','T1','T2','state_before','state_after']
    with csv_path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); w.writeheader(); w.writerows(rows)
    raw=csv_path.read_bytes(); csv_hash=hashlib.sha256(raw).hexdigest()
    gz_path=outdir/'SHA02_GENESIS_192_ROUND_TRACE.csv.gz'
    with gz_path.open('wb') as f:
        with gzip.GzipFile(fileobj=f,mode='wb',mtime=0,filename='') as gz: gz.write(raw)
    gz_hash=hashlib.sha256(gz_path.read_bytes()).hexdigest()
    meta={'experiment_id':'ARAKR-SHA02-GENESIS-192R-R1','classification':'EXECUTED_TEST / DETERMINISTIC_REFERENCE_TRACE','historical_recovery':False,'description':'Two SHA-256 compression blocks for the 80-byte Genesis header plus one block for the second SHA-256 digest; 3 x 64 = 192 rounds.','header_bytes':len(header),'compression_blocks':3,'rounds_per_block':64,'total_rounds':len(rows),'blocks':blocks,'c1_midstate':c1,'c2_first_sha256':c2,'c3_second_sha256':c3,'displayed_genesis_hash':display,'csv_file':csv_path.name,'csv_bytes':len(raw),'csv_sha256':csv_hash,'compressed_file':gz_path.name,'compressed_bytes':gz_path.stat().st_size,'compressed_sha256':gz_hash,'reproduction':'PYTHONPATH=04_IMPLEMENTATIONS/Python python 04_IMPLEMENTATIONS/Python/sha02_192_round_trace.py --output-dir build/sha02-192-round','limitations':['Fresh deterministic trace, not recovered historical SHA-02-R8 log.','Trace is generated by a Python SHA-256 compression implementation, not by reading Bitcoin Core private internal state.','Native CBlockHeader/HashWriter/CSHA256 integration is verified separately.','No mining-performance measurement is implied.']}
    (outdir/'SHA02_GENESIS_192_ROUND_TRACE_METADATA.json').write_text(json.dumps(meta,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    return meta

def main():
    p=argparse.ArgumentParser(); p.add_argument('--output-dir',type=Path,default=Path('build/sha02-192-round')); args=p.parse_args(); m=write_trace(args.output_dir)
    for k in ('experiment_id','compression_blocks','total_rounds','c1_midstate','c2_first_sha256','c3_second_sha256','displayed_genesis_hash','csv_bytes','csv_sha256','compressed_bytes','compressed_sha256'): print(f'{k}={m[k]}')
    print('RESULT=PASS')
if __name__=='__main__': main()
