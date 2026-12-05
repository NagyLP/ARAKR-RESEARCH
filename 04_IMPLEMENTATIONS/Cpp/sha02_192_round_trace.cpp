#include <array>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
#include <algorithm>

namespace {
constexpr std::array<uint32_t, 8> IV = {
    0x6a09e667u, 0xbb67ae85u, 0x3c6ef372u, 0xa54ff53au,
    0x510e527fu, 0x9b05688cu, 0x1f83d9abu, 0x5be0cd19u
};
constexpr std::array<uint32_t, 64> K = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,
    0xa2bfe8a1u,0xa81a664bu,0xc24b8b70u,0xc76c51a3u,0xd192e819u,0xd6990624u,0xf40e3585u,0x106aa070u,
    0x19a4c116u,0x1e376c08u,0x2748774cu,0x34b0bcb5u,0x391c0cb3u,0x4ed8aa4au,0x5b9cca4fu,0x682e6ff3u,
    0x748f82eeu,0x78a5636fu,0x84c87814u,0x8cc70208u,0x90befffau,0xa4506cebu,0xbef9a3f7u,0xc67178f2u
};
constexpr std::array<uint8_t, 80> HEADER = {
    0x01,0x00,0x00,0x00,0x00,0x00,0x00,0x00,
    0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,
    0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,
    0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,
    0x00,0x00,0x00,0x00,0x3b,0xa3,0xed,0xfd,0x7a,
    0x7b,0x12,0xb2,0x7a,0xc7,0x2c,0x3e,0x67,
    0x76,0x8f,0x61,0x7f,0xc8,0x1b,0xc3,0x88,
    0x8a,0x51,0x32,0x3a,0x9f,0xb8,0xaa,0x4b,
    0x1e,0x5e,0x4a,0x29,0xab,0x5f,0x49,0xff,
    0xff,0x00,0x1d,0x1d,0xac,0x2b,0x7c
};
constexpr char C1_EXPECTED[] = "bc909a336358bff090ccac7d1e59caa8c3c8d8e94f0103c896b187364719f91b";
constexpr char C2_EXPECTED[] = "af42031e805ff493a07341e2f74ff58149d22ab9ba19f61343e2c86c71c5d66d";
constexpr char C3_EXPECTED[] = "6fe28c0ab6f1b372c1a6a246ae63f74f931e8365e15a089c68d6190000000000";
constexpr char DISPLAY_EXPECTED[] = "000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f";

uint32_t rotr(uint32_t x, unsigned n) { return (x >> n) | (x << (32 - n)); }
std::string word_hex(uint32_t x) {
    std::ostringstream s; s << std::hex << std::nouppercase << std::setfill('0') << std::setw(8) << x; return s.str();
}
std::string state_hex(const std::array<uint32_t, 8>& s) {
    std::string out; for (auto v : s) out += word_hex(v); return out;
}
std::string bytes_hex(const std::vector<uint8_t>& bytes, bool reverse=false) {
    std::ostringstream s; s << std::hex << std::nouppercase << std::setfill('0');
    for (size_t i=0;i<bytes.size();++i) { size_t j=reverse?bytes.size()-1-i:i; s<<std::setw(2)<<static_cast<unsigned>(bytes[j]); }
    return s.str();
}
std::vector<std::array<uint8_t,64>> pad(const std::vector<uint8_t>& msg) {
    std::vector<uint8_t> d=msg; const uint64_t bits=static_cast<uint64_t>(msg.size())*8; d.push_back(0x80);
    while(d.size()%64!=56) d.push_back(0);
    for(int i=7;i>=0;--i) d.push_back(static_cast<uint8_t>((bits>>(i*8))&0xff));
    std::vector<std::array<uint8_t,64>> out;
    for(size_t p=0;p<d.size();p+=64){std::array<uint8_t,64>b{};std::copy_n(d.begin()+p,64,b.begin());out.push_back(b);}
    return out;
}
uint32_t read_be32(const uint8_t* p) { return (uint32_t(p[0])<<24)|(uint32_t(p[1])<<16)|(uint32_t(p[2])<<8)|uint32_t(p[3]); }
struct Row {
    size_t global_round; std::string pass, role; size_t block_index, round;
    uint32_t k,w,t1,t2; std::string before,after;
};
std::array<uint32_t,8> compress(const std::array<uint32_t,8>& initial,const std::array<uint8_t,64>& block,
                                const std::string& pass,const std::string& role,size_t block_index,
                                size_t offset,std::vector<Row>& rows) {
    std::array<uint32_t,64>w{}; for(size_t i=0;i<16;++i)w[i]=read_be32(block.data()+4*i);
    for(size_t i=16;i<64;++i){uint32_t x=w[i-15],y=w[i-2];uint32_t s0=rotr(x,7)^rotr(x,18)^(x>>3);uint32_t s1=rotr(y,17)^rotr(y,19)^(y>>10);w[i]=w[i-16]+s0+w[i-7]+s1;}
    uint32_t a=initial[0],b=initial[1],c=initial[2],d=initial[3],e=initial[4],f=initial[5],g=initial[6],h=initial[7];
    for(size_t r=0;r<64;++r){
        std::array<uint32_t,8> before={a,b,c,d,e,f,g,h};
        uint32_t big1=rotr(e,6)^rotr(e,11)^rotr(e,25);uint32_t ch=(e&f)^((~e)&g);uint32_t t1=h+big1+ch+K[r]+w[r];
        uint32_t big0=rotr(a,2)^rotr(a,13)^rotr(a,22);uint32_t maj=(a&b)^(a&c)^(b&c);uint32_t t2=big0+maj;
        uint32_t na=t1+t2,ne=d+t1; h=g;g=f;f=e;e=ne;d=c;c=b;b=a;a=na;
        std::array<uint32_t,8> after={a,b,c,d,e,f,g,h};
        rows.push_back({offset+r,pass,role,block_index,r,K[r],w[r],t1,t2,state_hex(before),state_hex(after)});
    }
    const std::array<uint32_t,8> working={a,b,c,d,e,f,g,h};
    std::array<uint32_t,8> out{};for(size_t i=0;i<8;++i)out[i]=initial[i]+working[i];return out;
}
std::vector<uint8_t> state_bytes(const std::array<uint32_t,8>&s){std::vector<uint8_t>o;for(auto x:s){o.push_back(x>>24);o.push_back(x>>16);o.push_back(x>>8);o.push_back(x);}return o;}
}

int main(int argc,char**argv){
    const std::string output=argc>1?argv[1]:"SHA02_GENESIS_192_ROUND_TRACE_CPP.csv";
    std::vector<uint8_t> header(HEADER.begin(),HEADER.end()); auto first=pad(header);
    std::vector<Row> rows;std::array<uint32_t,8>state=IV;
    const std::array<std::string,2>roles={"sha256_header_data","sha256_header_padding"};
    std::string c1;
    for(size_t i=0;i<first.size();++i){state=compress(state,first[i],"first_sha256",roles[i],i,rows.size(),rows);if(i==0)c1=state_hex(state);}
    auto c2bytes=state_bytes(state);auto second=pad(c2bytes);if(second.size()!=1)throw std::runtime_error("Second SHA-256 expected one padded block");
    state=compress(IV,second[0],"second_sha256","sha256_digest_padding",0,rows.size(),rows);
    auto c3bytes=state_bytes(state);std::string c2=bytes_hex(c2bytes),c3=bytes_hex(c3bytes),display=bytes_hex(c3bytes,true);
    std::cout<<"header_bytes="<<HEADER.size()<<"\ntotal_rounds="<<rows.size()
             <<"\nC1="<<c1<<"\nC2="<<c2<<"\nC3="<<c3
             <<"\nDISPLAYED_GENESIS_HASH="<<display<<"\n";
    if(rows.size()!=192||c1!=C1_EXPECTED||c2!=C2_EXPECTED||c3!=C3_EXPECTED||display!=DISPLAY_EXPECTED){
        std::cerr<<"Reference mismatch: see computed C1/C2/C3/display values above\n";
        return 1;
    }
    std::ofstream out(output,std::ios::binary);if(!out){std::cerr<<"Cannot open output\n";return 2;}
    out<<"global_round,sha_pass,block_role,block_index_in_pass,round_in_block,K,W,T1,T2,state_before,state_after\n";
    for(const auto&r:rows)out<<r.global_round<<','<<r.pass<<','<<r.role<<','<<r.block_index<<','<<r.round<<','<<word_hex(r.k)<<','<<word_hex(r.w)<<','<<word_hex(r.t1)<<','<<word_hex(r.t2)<<','<<r.before<<','<<r.after<<'\n';
    out.close();
    std::cout<<"total_rounds="<<rows.size()<<"\nC1="<<c1<<"\nC2="<<c2<<"\nC3="<<c3<<"\nDISPLAYED_GENESIS_HASH="<<display<<"\nRESULT=PASS\n";
    return 0;
}
