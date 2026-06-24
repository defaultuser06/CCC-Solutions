#include <iostream>
#include <vector>
#include <random>
#include <string>
using namespace std;

string rnd(int sz){
    mt19937 generator{random_device{}()};
    uniform_int_distribution<int> distribution{'a', 'z'};
    string rand_str(sz, '\0');
    for (auto &dis : rand_str)
        dis = distribution(generator);
    return rand_str;
}

int main(){
    int n,m,r,c;
    cin>>n>>m>>r>>c;
    vector<string> poster(n);
    if (r<n and c<m){
        for (int x=0;x<r;x++){
            poster[x] = string(m,'a');
        }
        for (int x=r;x<)
    }
}