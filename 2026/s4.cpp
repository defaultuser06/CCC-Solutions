#define _GLIBCXX_DEBUG
#include <iostream>
#include <vector>
#include <algorithm>
#include <set>
using namespace std;

struct BIT{
    vector<int> arr;
    vector<int> sum;
    BIT(int s){
        arr.resize(s);
        sum.resize(s);
    }
    void inc(int i,int x){
        while (i<sum.size()){
            sum[i]+=x;
            i+=(i&-i);
        }
    }
    int range(int i){
        int total=0;
        while (i){
            total+=sum[i];
            i-=(i&-i);
        }
        return total;
    }
};

int main(){
    int n,k;
    cin>>n>>k;
    vector<int> a(n);
    int gt=0;
    for (int i=0;i<n;i++){
        cin>>a[i];
        gt=max(gt,a[i]);
        if (a[i]==0 && k){
            a[i]=gt;
        }
    }
    BIT x(1000005);
    int ans=0;
    for (auto i=a.rbegin();i!=a.rend();i++){
        int v=*i;
        int nle = x.range(v);
        ans=max(ans,nle);
        x.inc(v+1,1);
    }
    cout<<ans<<"\n";
}