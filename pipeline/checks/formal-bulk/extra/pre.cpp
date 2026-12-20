// Filter by last two bytes of operator word before an ASCII digit; no captures.
static bool p2[65536];
extern "C" void seed(unsigned char *a,int n){for(int i=0;i<n;i+=2)p2[a[i]*256+a[i+1]]=true;}
static unsigned char lower(unsigned char c){return c>=65&&c<=90?c+32:c;}
extern "C" int fast(unsigned char*s,int n){
 int f=0,ends=0;
 for(int j=0;j<n;j++){
  unsigned c=s[j];
  if(c==45||c==41||c==46||c==0xe2||c==0xef||c==0xe3){if(++ends>=2)f|=1;}
  if(c==34||c==0xe2||c==0xc2||c==0xe3)f|=2;
  if(!(f&4)&&j+1<n&&(c==32||c==9||c==160)&&s[j+1]>=48&&s[j+1]<=57&&j>=2){
    int z=j-(c==160&&s[j-1]==194?2:1);
    while(z>0&&(s[z]==32||s[z]==9||s[z]==160&&s[z-1]==194))z-=s[z]==160?2:1;
    if(z>=1&&(s[z]>=128||s[z-1]>=128||p2[lower(s[z-1])*256+lower(s[z])]))f|=4;
  }
 }
 return f;
}
