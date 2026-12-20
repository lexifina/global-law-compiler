#include <algorithm>
#include <cstdio>
#include <cstring>
#include <vector>
struct key{unsigned char bytes[48];bool operator<(const key& x)const{return memcmp(bytes,x.bytes,48)<0;}};
int main(){auto f=fopen("unpacked","rb");fseek(f,0,SEEK_END);size_t n=ftell(f)/48;rewind(f);std::vector<key> a(n);if(fread(a.data(),48,n,f)!=n)return 1;fclose(f);std::sort(a.begin(),a.end());f=fopen("keys.tmp","wb");return fwrite(a.data(),48,n,f)!=n||fclose(f)!=0;}
