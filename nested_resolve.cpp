#include <algorithm>
#include <array>
#include <cstdlib>
#include <set>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

using Clause = std::vector<int>;
using namespace std;
constexpr int N=108, S=2*N+1;
int cmpvar[S][S];
long long line_no = 0;
int id = 0;
void require(bool ok, const char* why) {
    if (!ok) {
        cerr << "rejected, line " << line_no << ", id " << id << ", " << why << "\n";
        exit(1);
    }
}
bool must_precede(int x, int y) {
    int a=abs(x), b=abs(y);
    if (b>27) return a<=27;
    return a<=3 && b>6;
}
int main(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    // Array index x represents x-N. Orient the forced edges first, in both directions.

    for(int x=0;x<S;++x) for(int y=0;y<S;++y) if(must_precede(x-N,y-N)){
        require(cmpvar[x][y]==0,"inconsistent order constraints");
        cmpvar[x][y]=1; cmpvar[y][x]=-1;
    }
    int nv=1;
    for(int x=0;x<S;++x) for(int y=x+1;y<S;++y) if(!cmpvar[x][y]){
        cmpvar[x][y]=++nv; cmpvar[y][x]=-nv;
    }
    // Before reporting success, identify every cited source as an axiom.
    set<array<int,3>> missing;
    vector<Clause> db(1);
    vector<bool> seen(1);
    vector<int> resolvent(nv+1,0);
    vector<int> touched;
    long long refs=0,resolutions=0,skips=0,weaken=0,nunit=0,nap=0,ntrans=0,ninf=0;
    string s;
    while(getline(cin,s)) {
        ++line_no;
        require(id==0 || !db[id].empty(),"extra data after empty clause");
        int prev=id;
        istringstream row(s);
        require(bool(row>>id) && id>0 && id==prev+1,"unexpected label");
        db.resize(id+1); seen.resize(id+1,false);
        auto &target = db[id];
        int lit;
        while(true){
            require(bool(row>>lit),"clause parse failure");
            if(lit==0) break;
            require(lit>=-nv && lit<=nv,"unknown comparison");
            target.push_back(lit);
        }
        row>>ws;
        if(row.eof()){
            require(ninf==0,"late source");
            if(id==1){require(target==Clause{1},"wrong unit axiom"); ++nunit;}
            else {
                require(target.size()==3,"wrong axiom size");
                require(missing.insert({target[0],target[1],target[2]}).second,"duplicate source");
            }
        } else {
            vector<int> hints;
            int k;
            while(true){
                require(bool(row>>k),"missing final zero");
                if(!k) break;
                require(k>0 && k<id && seen[k],"bad reference");
                hints.push_back(k);
            }
            require(hints.size()>0,"no hints");
            refs+=hints.size();
            // Derive a subclause of the target by reverse resolution.
            // Every nonzero entry records one literal in the current resolvent.
            auto include=[&](int a){
                int& r=resolvent[abs(a)];
                require(!r || r==a,"tautological resolvent");
                if(!r) touched.push_back(abs(a));
                r=a;
            };
            for(int a:db[hints.back()]) include(a);
            hints.pop_back();
            while(!hints.empty()){
                const auto& left=db[hints.back()];
                hints.pop_back();
                int pivot=0;
                for(int a:left) if(resolvent[abs(a)]==-a){
                    require(!pivot || pivot==a,"multiple complementary pairs");
                    pivot=a;
                }
                if(!pivot){ ++skips; continue; }
                resolvent[abs(pivot)]=0;
                for(int a:left) if(a!=pivot) include(a);
                ++resolutions;
            }
            bool weakened=false;
            for(int a:target){
                if(resolvent[abs(a)]!=a) weakened=true;
                else resolvent[abs(a)]=0;
            }
            for(int v:touched) require(!resolvent[v],"failed to derive target by resolution");
            touched.clear();
            weaken+=weakened; ++ninf;
        }
        row>>ws;
        require(row.eof(),"unexpected trailing data");
        seen[id]=true;
    }
    require(cin.eof() && id>0 && db[id].empty(),"missing final contradiction");
    for(int a=0;a<S;++a)for(int step=1;a+3*step<S;++step){
        int b=a+step,c=b+step,d=c+step;
        for(int p: {-1,1})
            nap+=missing.erase({p*cmpvar[a][b], p*cmpvar[b][c], p*cmpvar[c][d]});
    }
    for(int a=0;a<S;++a)for(int b=a+1;b<S;++b)for(int c=b+1;c<S;++c){
        for(int p: {-1,1})
            ntrans+=missing.erase({p*cmpvar[a][b], p*cmpvar[b][c], p*cmpvar[c][a]});
    }
    require(missing.empty(),"unrecognized axiom");
    require(nunit==1 && ninf>0,"unit and derivation required");
    cout<<"PASS lines="<<line_no<<" unit="<<nunit<<" AP="<<nap<<" transitive="<<ntrans<<" derived="<<ninf
        <<" refs="<<refs<<" resolutions="<<resolutions<<" skipped="<<skips<<" weakened="<<weaken<<" empty="<<id<<"\n";
}
