#include <iostream>
#include <vector>
#include <unordered_map>
using namespace std;
int main(){
    int n;cin>>n;
    unordered_map<string,string> m;
    vector<string> p1a(n);
    for (int i=0;i<n;i++){
        cin>>p1a[i];
    }
    for (int i=0;i<n;i++){
        string p2;cin>>p2;
        string p1 = p1a[i];
        m[p1] = p2;
        if ((p1==p2) or (m.find(p2)!=m.end() and m[p2]!=p1)){
            cout<<"bad"<<endl;
            return 0;
        }
    }
    cout<<"good"<<endl;
}