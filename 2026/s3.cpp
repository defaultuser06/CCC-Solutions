#include <iostream>
#include <vector>
#include <random>
using namespace std;
#define int long long
bool divisible(int a,int b){
    return (a/b)*b==a;
}
bool cdg(int a,int b){
    if (a==b && a!=1) return true;
    for (int i=2;i<10000000;i++){
        if (divisible(a,i) && divisible(b,i)){
            return true;
        }
        if (i>a and i>b){
            return false;
        }
    }
    return false;
}
signed main(){
    int n;
    cin>>n;
    vector<int> a(n);
    vector<int> oddix;
    vector<int> evenix;
    int neven=0;
    int nodd=0;
    for (int i=0;i<n;i++){
        cin>>a[i];
        if (a[i]&1){
            nodd+=1;
            if (oddix.size()<5)oddix.push_back(i);
        } else{
            neven+=1;
            if (evenix.size()<5)evenix.push_back(i);
        }
    }

    if (a[0]==-1){
        // djfosg
        cout<<"100\n";
        srand(42);
        int x=0;
        for (int i=0;i<100;i++){
            int a=rand()%10+1;
            int b=rand()%10+1;
            cout<<a<<" "<<b<<"\n";
            for (int j=0;j<a;j++){
                x++;
                cout<<x;
                if (j<a-1){
                    cout<<" ";
                } else{
                    cout<<"\n";
                }
            }
            for (int j=0;j<b;j++){
                x++;
                cout<<x;
                if (j<b-1){
                    cout<<" ";
                } else{
                    cout<<"\n";
                }
            }
        }
        return -1;
    }

    if (n==2){
        if (cdg(a[0],a[1])){
            cout<<"YES\n";
            cout<<"1 1\n";
            cout<<"1\n";
            cout<<"2\n";
        } else{
            cout<<"NO\n";
        }
    } else if (n==3 && neven==0){
        if (cdg(a[0],a[1])){
            cout<<"YES\n";
            cout<<"1 1\n";
            cout<<"1\n";
            cout<<"2\n";
        }
        else if (cdg(a[1],a[2])){
            cout<<"YES\n";
            cout<<"1 1\n";
            cout<<"2\n";
            cout<<"3\n";
        }
        else if (cdg(a[0],a[2])){
            cout<<"YES\n";
            cout<<"1 1\n";
            cout<<"1\n";
            cout<<"3\n";
        }
        else if (cdg(a[0]+a[1],a[2])){
            cout<<"YES\n";
            cout<<"2 1\n";
            cout<<"1 2\n";
            cout<<"3\n";
        }
        else if (cdg(a[0]+a[2],a[1])){
            cout<<"YES\n";
            cout<<"2 1\n";
            cout<<"1 3\n";
            cout<<"2\n";
        }
        else if (cdg(a[1]+a[2],a[0])){
            cout<<"YES\n";
            cout<<"2 1\n";
            cout<<"2 3\n";
            cout<<"1\n";
        } else{
            cout<<"NO\n";
        }
    }
    else if (neven==0){
        cout<<"YES\n";
        cout<<"2 2\n";
        cout<<oddix[0]+1<<" "<<oddix[1]+1<<"\n";
        cout<<oddix[2]+1<<" "<<oddix[3]+1<<"\n";
    } else if (neven==1){
        cout<<"YES\n";
        cout<<"2 1\n";
        cout<<oddix[0]+1<<" "<<oddix[1]+1<<"\n";
        cout<<evenix[0]+1<<"\n";
    } else{
        cout<<"YES\n";
        cout<<"1 1\n";
        cout<<evenix[0]+1<<"\n";
        cout<<evenix[1]+1<<"\n";
    }
}
// 3 odd: try all
// 2 odd 1 even: make even
// 3 odd 1 even: make even