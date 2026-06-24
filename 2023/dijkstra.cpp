#define _GLIBCXX_DEBUG
#include <iostream>
#include <queue>
#include <vector>
using namespace std;
int main(){
    int n,m;cin>>n>>m;
    vector<vector<pair<int,int>>> adj(n+100,vector<pair<int,int>>());
    for (int i=0;i<m;i++){
        int a,b,d;cin>>a>>b>>d;
        a--;b--;
        adj[a].push_back(make_pair(b,d));
        adj[b].push_back(make_pair(a,d));
    }
    priority_queue<pair<int,int>> q;
    vector<int> dist(n,-1);
    q.push(make_pair(0,0));
    dist[0] = 0;
    while (!q.empty()){
        pair<int,int> node = q.top();q.pop();
        for (auto dest:adj[node.second]){
            if (dest.second+dist[node.second]<dist[dest.first] or dist[dest.first]==-1){
                dist[dest.first] = dest.second+node.first;
                printf("jump from %d(%d) to %d(%d) hop %d\n",node.second,node.first,dest.first,dist[dest.first],dest.second);
                q.push(make_pair(dist[dest.second],dest.first));
            }
        }   
    }
    for (int i=0;i<n;i++){
        cout<<dist[i]<<endl;
    }
}