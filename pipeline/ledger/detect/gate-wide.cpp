// Byte preselector. No Unicode normalisation here. Positive masks always checked on original text.
#include <cstdint>
#include <cstring>
#include <cctype>
static inline bool word(unsigned char c){ return c>=128 || (c|32)>='a' && (c|32)<='z'; }
static inline bool eqascii(const char*p,const char*q,int n){
 for(int i=0;i<n;i++)if((p[i]|32)!=q[i])return false;return true;
}
static inline bool digit(char c){return c>='0' && c<='9';}
static inline bool same(const char*p,const char*q,int n){
 if(*p==*q)return memcmp(p,q,n)==0;
 return (*p|32)==(*q|32) && memcmp(p+1,q+1,n-1)==0;
}
static inline void index4(const char*,int,unsigned&,bool);
extern "C" unsigned mask(const char*t,int n){
 unsigned v=0;int i=0,balance=0,prev=0,last=0,nlabels=0,ndays=0,ndigits=0,ranges=0;bool years=false, slash=false;
 while(i<n){unsigned char c=t[i];int s=i++;
  if(word(c)){
   while(i<n && word(t[i]))i++;
   int m=i-s;
   if(m>1 && m<=40 && m==last-prev && s-last==1 && (t[last]==' '||t[last]=='\n'||t[last]=='\t') && same(t+prev,t+s,m))v|=1;
   if(m==6 && same(t+s,"expire",6) || m==7 && same(t+s,"expires",7) || m==6 && same(t+s,"sunset",6))v|=128;
   if((m==5 || (m==6 && (t[s+5]|32)=='e')) && eqascii(t+s,"total",5))v|=32;
   if((m==5 && eqascii(t+s,"shall",5)) || (m==4 && eqascii(t+s,"must",4)) || (m==3 && eqascii(t+s,"may",3)))v|=256;
   if((m==5 && same(t+s,"shall",5)) || (m==5 && same(t+s,"droit",5)) || (m==4 && same(t+s,"must",4)) || (m==5 && same(t+s,"means",5)))v|=256;
   prev=s;last=i;continue;
  }
  if(digit(c)){
   while(i<n && digit(t[i]))i++;
   int m=i-s;ndigits++;
   if(m>=3 && m<=5) years=true;
   if(m<=2 && (m==1 || c<='3'))ndays++;
   if(i<n && (t[i]=='-'||t[i]=='/'||t[i]==' '||t[i]=='a'||(t[i]=='t' && i+1<n && t[i+1]=='o') ||
      ((unsigned char)t[i]==195 && i+1<n && (unsigned char)t[i+1]==160) ||
      ((unsigned char)t[i]==226 && i+2<n && (unsigned char)t[i+1]==128 && (unsigned char)t[i+2]==147)))ranges++;
   if((s>0 && t[s-1]=='(' && i<n && t[i]==')') || (i+2<n && t[i]==' ' && t[i+1]=='(' && word(t[i+2])))v|=4;
   continue;
  }
  if(c=='(')balance++;
  if(c==')')balance--;
  if(c=='/')slash=true;
  if(c=='\n' && i+2<n && (t[i]=='(' || digit(t[i]) || t[i+1]=='.'||t[i+1]==')'))nlabels++;
  if(c=='\n' && i<n && (t[i]==' ' || t[i]=='\t')){
   int j=i;while(j<n && j-i<16 && (t[j]==' ' || t[j]=='\t'))j++;
   if(j+2<n && (t[j]=='(' || digit(t[j]) || t[j+1]=='.' || t[j+1]==')'))nlabels++;
  }
  if(c=='+' && i<n)v|=32;
 }
 if(balance!=0)v|=2;
 if(nlabels>=1)v|=8|512;
 if(years && ndays)v|=4; if(n>=10)index4(t,n,v,false);
 if(slash && ndigits>=2)v|=16;
 if(ranges>=3 && ndigits>=4)v|=64;
 return v;
}
extern "C" void scan(const char*t,const int32_t* offsets,uint16_t* out,int n){
 for(int i=0;i<n;i++)out[i]=mask(t+offsets[i],offsets[i+1]-offsets[i]);
}
// Bloom prefilter on exact 4-token windows. Validated again in Unicode in Python.
static uint64_t bloom[65536];
static inline unsigned key(const uint32_t* p){return (((p[0]*53+p[1])*53+p[2])*53+p[3])*2654435761U;}
static inline uint32_t hashw(const char*t,int i,int j){uint32_t h=17;for(;i<j;i++)h=h*31+(unsigned char)(t[i]|32);return h;}
static inline void index4(const char*t,int n,unsigned &v,bool fill){
 uint32_t p[4]={};int i=0,j=0;
 while(i<n){
  if(word(t[i])){int a=i++;while(i<n && word(t[i]))i++;
   p[0]=p[1];p[1]=p[2];p[2]=p[3];p[3]=hashw(t,a,i);
   if(++j>=4){unsigned k=key(p);auto &r=bloom[k>>16];uint64_t bit=1ULL<<(k&63);
    if(fill)r|=bit;else if(r&bit){v|=1024;return;}}
  }else if(!isspace((unsigned char)t[i++]))j=0;
 }
}
extern "C" void seed(const char*t,int n){unsigned v=0;index4(t,n,v,true);}
