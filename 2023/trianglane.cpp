#include <iostream>
#include <vector>
#include <array>
#include <deque>
#define _GLIBCXX_ASSERTIONS
#define _GLIBCXX_DEBUG
using namespace std;

int bfs(int lane,int triangle,array<vector<bool>,2> &dt,vector<vector<bool>> &visited){
    deque<pair<int,int>> queue;
    queue.push_back(make_pair(lane,triangle));
    int totalarea = 0;
    while (!queue.empty()){
        int ln,tr;
        pair<int,int> c = queue.front();queue.pop_front();
        ln = c.first;tr = c.second;
        if (visited[ln][tr] or !dt[ln][tr])
            continue;
        visited[ln][tr]=true;
        totalarea+=3;

        if (tr<dt[0].size()-1 and dt[ln][tr+1]){
            queue.push_back(make_pair(ln,tr+1));
            totalarea--;
        }
        if (tr>0 and dt[ln][tr-1]){
            queue.push_back(make_pair(ln,tr-1));
            totalarea--;
        }
        if (ln==0 and dt[ln+1][tr] and tr%2==0){
            queue.push_back(make_pair(ln+1,tr));
            totalarea--;
        }
        if (ln==1 and dt[ln-1][tr] and tr%2==0){
            queue.push_back(make_pair(ln-1,tr));
            totalarea--;
        }
    }
    return totalarea;
}

int main(){
    int n;cin>>n;
    array<vector<bool>,2> dt;
    for (int lane=0;lane<2;lane++){
        for (int i=0;i<n;i++){
            int val;cin>>val;
            dt[lane].push_back(val);
        }
    }

    int ta = 0;
    vector<vector<bool>> visited(2, vector<bool>(dt[0].size(), false));
    for (int lane=0;lane<2;lane++){
        for (int i=0;i<n;i++){
            ta+=bfs(lane,i,dt,visited);
        }
    }
    cout << ta << endl;
}