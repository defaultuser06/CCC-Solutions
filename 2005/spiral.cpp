// ccc 05 j4 - death spiral
#define _GLIBCXX_DEBUG
#include <vector>
#include <iostream>
using namespace std;
inline bool is_valid(vector<vector<bool>>* v,int x, int y){
    printf("checking %d %d\n",x,y);
    printf("%d < %d, %d < %d, VALID %s\n", x, (*v).size(), y, (*v)[0].size(), (*v)[x][y]?"true":"false");
    return (x>=0 and x<(*v).size() and y>=0 and y<=(*v)[0].size() and !(*v)[x][y]);
}
void printgrid(vector<vector<bool>>* v){
    for (int i=0;i<(*v).size();i++){
        for (int j=0;j<(*v)[0].size();j++){
            cout<<(*v)[i][j]<<" ";
        }
        cout<<endl;
    }
    cout<<endl;
}
void head_dir(vector<vector<bool>>* v,int* x,int* y,int x1, int y1,int x2,int y2, int* steps){
    printf("steps: %d, p: %d,%d, 1: %d,%d, 2: %d,%d\n",*steps,*x,*y,x1,y1,x2,y2);
    while (*steps and is_valid(v,*x+x1,*y+y1) and is_valid(v,*x+x2,*y+y2)){
        printf("at %d %d\n",*x,*y);
        // try to head x1, y1
        if (is_valid(v,*x+x1,*y+y1)){
            *x += x1;
            *y += y1;
            *steps -= 1;
            (*v)[*x][*y] = true;
        } else{ // head x2, y2
            *x+=x2;
            *y+=y2;
            *steps -= 1;
            (*v)[*x][*y] = true;
        }
        printf("at %d %d\n",*x,*y);
        printgrid(v);
    }
}
int main(){
    int w,h,cw,ch,steps;
    cin>>w>>h>>cw>>ch>>steps;
    vector<vector<bool>> v(w,vector<bool>(h,false));
    for (int i=0;i<cw;i++){
        for (int j=0;j<ch;j++){
            v[i][j] = true;
            v[w-i-1][j] = true;
            v[i][h-j-1] = true;
            v[w-i-1][h-j-1] = true;
        }
    }
    int x = cw;
    int y = 0;
    printf("d\n");
    while (steps){
        head_dir(&v,&x,&y,1,0,0,1,&steps);
        head_dir(&v,&x,&y,0,1,-1,0,&steps);
        head_dir(&v,&x,&y,-1,0,0,-1,&steps);
        head_dir(&v,&x,&y,0,-1,1,0,&steps);
    }
    cout<<x+1<<endl<<y+1<<endl;
}