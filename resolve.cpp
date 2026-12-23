#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

using Clause = std::vector<int>;
using namespace std;
constexpr int H=20, S_MAX = 271;
int N, S;
bool strict;
int cmpvar[S_MAX][S_MAX];
bool natural_step[S_MAX][S_MAX];
long long line_no = 0;
int id = 0;
void require(bool ok, const char* why) {
    if (!ok) {
        cerr << "rejected, line " << line_no << ", id " << id << ", " << why << "\n";
        exit(1);
    }
}
bool must_precede(int x, int y) {
    return x!=y && (abs(y) >= 5*abs(x)+int(strict) || (y==H && abs(x)<H));
}
struct Source {
    int a, b, c;
};
int main(int argc, char **argv){
    require(argc==2 && (string(argv[1])=="120" || string(argv[1])=="135"),"specify 120 (weak) or 135 (strict)");
    N=atoi(argv[1]);
    S=2*N+1;
    strict=N==135;
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    // Array index x represents x-N. Orient the forced edges first, in both directions.
    int nforced = 0;
    for(int x=0;x<S;++x) for(int y=0;y<S;++y) if(must_precede(x-N,y-N)){
        require(cmpvar[x][y]==0,"inconsistent order constraints");
        cmpvar[x][y]=1; cmpvar[y][x]=-1; ++nforced;
    }
    int nv=1;
    for(int x=0;x<S;++x) for(int y=x+1;y<S;++y) if(!cmpvar[x][y]){
        cmpvar[x][y]=++nv; cmpvar[y][x]=-nv;
    }
    // Source labels follow the discovery program. Excluding any axioms here is sound.
    vector<Source> src{{0,0,0},{1,0,0}};
    for(int start=0;start<S;++start) for(int delta=1;start+3*delta<S;++delta){
        array<int,3> forward;
        for(int i=0;i<3;++i){
            int x=start+i*delta, y=x+delta;
            forward[i]=cmpvar[x][y];
            natural_step[x][y]=true;
        }
        // A decreasing occurrence order falsifies the first clause, an increasing one the second.
        src.push_back({forward[0],forward[1],forward[2]});
        src.push_back({-forward[0],-forward[1],-forward[2]});
    }
    const int last_ap=int(src.size())-1;
    for(int x=0;x<S;++x) for(int y=x+1;y<S;++y) for(int z=y+1;z<S;++z){
        if(z-x>N/3 && !natural_step[x][z] && abs(cmpvar[x][z])!=1) continue;
        // A 3-cycle in either direction is forbidden.
        for(int sign: {1,-1}){
            int a=sign*cmpvar[x][y], b=sign*cmpvar[y][z], c=sign*cmpvar[z][x];
            if(a!=1 && b!=1 && c!=1) src.push_back({a,b,c});
        }
    }
    cout<<"forced="<<nforced<<" free="<<nv-1<<" nv="<<nv<<" sources="<<src.size()-1<<" last_ap="<<last_ap<<"\n";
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
        require(bool(row>>id) && id>prev && id<20000000,"unexpected label");
        db.resize(id+1); seen.resize(id+1,false);
        auto &target = db[id];
        int lit;
        while(true){
            require(bool(row>>lit),"clause parse failure");
            if(lit==0) break;
            require(lit>=-nv && lit<=nv,"unknown comparison");
            target.push_back(lit);
        }
        if(size_t(id)<src.size()){
            auto ax=src[id];
            if(id==1){require(target==Clause{1},"wrong unit axiom"); ++nunit;}
            else {
                require(target==Clause{ax.a,ax.b,ax.c},"bad source or label");
                (id<=last_ap?nap:ntrans)++;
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
    cout<<"PASS lines="<<line_no<<" unit="<<nunit<<" AP="<<nap<<" transitive="<<ntrans<<" derived="<<ninf
        <<" refs="<<refs<<" resolutions="<<resolutions<<" skipped="<<skips<<" weakened="<<weaken<<" empty="<<id<<"\n";
}
