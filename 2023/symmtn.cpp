#include <iostream>
#include <vector>
#define _GLIBCXX_ASSERTIONS
#define _GLIBCXX_DEBUG
using namespace std;
int main(){
    int n;cin>>n;
    vector<int> height(n);
    for (int i=0;i<n;i++){
        cin >> height[i];
    }

    vector<vector<int>> symScoreSingularCenter(n,vector<int>());
    for (int i=0;i<n;i++){ // use i as center
        symScoreSingularCenter[i].push_back(0);
        printf("center @ %d width %d, total asm %d\n",i,0,symScoreSingularCenter[0][0]);
        for (int s=1;s<min(i,n-i-1);s++){ // width s
            symScoreSingularCenter[i].push_back(symScoreSingularCenter[i][symScoreSingularCenter[i].size()-1]+abs(height[i-s]-height[i+s]));
            printf("single center @ %d width %d, total asm %d\n",i,s,symScoreSingularCenter[i][s]);
        }
    }
    vector<vector<int>> symScoreDoubleCenter(n-1);
    for (int i=0;i<n-1;i++){
        symScoreDoubleCenter[i].push_back(abs(height[i]-height[i+1]));
        for (int s=1;s<=min(i,n-i-2);s++){
            symScoreDoubleCenter[i].push_back(symScoreDoubleCenter[i][s]+abs(height[i-s]-height[i+s+1]));
        }
    }

    cout << "0 ";
    for (int w=0;w<n;w++){
        int wb = 0x7FFFFFFF;
        for (int l=1;l<n-w;l++){
            if (w%2==0)
                wb = min(wb,symScoreDoubleCenter[l][w]);
            else
                wb = min(wb,symScoreSingularCenter[l][w]);
        }
        cout << wb << " ";
    }
    cout << "\n";
}