// Standalone whole-set classifier. Uses only a compressed table from stdin.
// Auditing mode also streams a read-B table for checking every output.
#include <array>
#include <cstdint>
#include <iostream>
#include <string>
#include <limits>
#include <stdexcept>
#include <vector>
#include <algorithm>
using namespace std;
using I = int64_t;
using Row = array<I,3>;
using Two = array<I,2>;
void ensure(bool p) {if (!p) throw runtime_error("invalid input or overflow risk");}
struct Packed {
    vector<I> weights;
    Two cuts, labels;
    int n; I scale;
    explicit Packed(istream& in) {
        string block; ensure(bool(in>>block));
        size_t pos=0;
        auto get=[&](I k){I x=0;while(k-->0){ensure(pos<block.size());char c=block[pos++];
            ensure(c=='0'||c=='1');x=2*x+(c=='1');}return x;};
        n=get(6);int d=get(4),width=get(6);ensure(1<n&&n<=30&&d<=10&&0<width&&width<=40);
        scale=1;while(d-->0)scale*=10;
        I total=0;for(int i=0;i<n;++i){I v=get(width);weights.push_back(v);total+=v;}
        ensure(total==100*scale);
        for(int j=0;j<2;++j){labels[j]=get(7);ensure(0<labels[j]&&labels[j]<100);cuts[j]=scale*labels[j];}
        ensure(pos==block.size());
    }
    unsigned classify(I x)const{return (x>=cuts[0])|((x>=cuts[1])<<1);}
};
struct Tracker {
    I cut1,cut2,label;
    I yes=0,ties=0,storageTies=0,single=0,both=0,shorter=0,larger=0,bad=0;
    I maxLost=-1,minWon=numeric_limits<I>::max();
    Tracker(I a,I b,I c):cut1(a),cut2(b),label(c){}
    void observe(const Row& s,bool q) {
        auto [p,t,r]=s;
        bool hit=p>=cut1;
        yes+=hit; ties+=p==cut1;storageTies+=t==cut2;
        if(hit)minWon=min(minWon,t);else maxLost=max(maxLost,t);
        bad+=q!=hit; single+=q!=(p>cut1); both+=(t>cut2)!=(p>cut1);
        shorter+=hit&&r<label*100; larger+=!hit&&r>=label*100;
    }
    void report()const{
        for(I x:{yes,ties,storageTies,maxLost,minWon,bad,single,both,shorter,larger})cout<<x<<' ';
        cout<<'\n';
    }
};
int main(){
    Packed z(cin); const auto n=z.n; Two cuts; vector<Row> a(n); Row s{};
    for(I& c:cuts)ensure(bool(cin>>c)&&c>0&&c<1000000000000LL);
    for(int i=0;i<n;++i){
        auto& [p,t,r]=a[i];t=z.weights[i];
        ensure(bool(cin>>p>>r)&&p>0&&p<1000000000000LL&&0<r&&r<=10000);
    }
    vector<Tracker> track;
    for(int j=0;j<2;++j)track.emplace_back(cuts[j],z.cuts[j],z.labels[j]);
    unsigned prev=0;
    array<I,4> histogram={};
    vector<array<I,4>> size_class(n+1);int selected=0;
    for(unsigned i=0;i<(1u<<n);++i){
        unsigned mask=i^(i>>1);
        if(i){unsigned delta=mask^prev;int k=__builtin_ctz(delta);int sign=(mask&delta)?1:-1;
            for(int j=0;j<3;++j)s[j]+=sign*a[k][j];}
        prev=mask;
        unsigned cls=z.classify(s[1]);
        histogram[cls]++;
        selected=__builtin_popcount(mask);size_class[selected][cls]++;
        for(int j=0;j<2;++j)track[j].observe(s,cls&(1u<<j));
    }
    for(auto& t:track)t.report();
    for(I x:histogram)cout<<x<<' ';
    for(auto row:size_class){cout<<"\n";for(I x:row)cout<<x<<" ";}
    cout<<'\n';
}
