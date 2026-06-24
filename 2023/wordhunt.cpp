#include <iostream>
#include <vector>
#include <string>
using namespace std;
int count = 0;
void search(int x, int y, vector<vector<char>> *grid,string* word,int index,char dir){
    if (index==word->size()-1){
        count++;
        return;
    if (x>0 and y>0 and x<grid->size() and y<(*grid)[0].size() and (*grid)[x][y]==*(word[index].c_str())){
        } else{
            if (dir=='W'){
                search(x,y-1,grid,word,index+1,'W');
                search(x-1,y,grid,word,index+1,'A');
                search(x+1,y,grid,word,index+1,'D');
            } else if (dir=='E'){
                search(x+1,y-1,grid,word,index+1,'E');
                search(x-1,y-1,grid,word,index+1,'Q');
                search(x+1,y+1,grid,word,index+1,'C');
            } else if (dir=='D'){
                search(x+1,y,grid,word,index+1,'D');
                search(x,y-1,grid,word,index+1,'W');
                search(x,y+1,grid,word,index+1,'X');
            } else if (dir=='C'){
                search(x+1,y-1,grid,word,index+1,'E');
                search(x+1,y+1,grid,word,index+1,'C');
                search(x-1,y+1,grid,word,index+1,'Z');
            } else if (dir=='X'){
                search(x,y+1,grid,word,index+1,'X');
                search(x-1,y,grid,word,index+1,'A');
                search(x+1,y,grid,word,index+1,'D');
            } else if (dir=='Z'){
                search(x+1,y+1,grid,word,index+1,'C');
                search(x-1,y+1,grid,word,index+1,'Z');
                search(x-1,y-1,grid,word,index+1,'Q');
            } else if (dir=='A'){
                search(x-1,y,grid,word,index+1,'A');
                search(x,y-1,grid,word,index+1,'W');
                search(x,y+1,grid,word,index+1,'X');
            } else if (dir=='Q'){
                search(x-1,y-1,grid,word,index+1,'Q');
                search(x-1,y+1,grid,word,index+1,'Z');
                search(x+1,y-1,grid,word,index+1,'E');
            }
        }
    }
}
int main(){
    string word;cin>>word;
    int w,h;cin>>w>>h;
    vector<vector<char>> grid(w,vector<char>(h));
    for (int i=0;i<w;i++){
        for (int j=0;j<h;j++){
            cin>>grid[i][j];
        }
    }
    for (int i=0;i<w;i++){
        for (int j=0;j<h;j++){
            search(i,j,&grid,&word,0,'W');
            search(i,j,&grid,&word,0,'E');
            search(i,j,&grid,&word,0,'D');
            search(i,j,&grid,&word,0,'C');
            search(i,j,&grid,&word,0,'X');
            search(i,j,&grid,&word,0,'Z');
            search(i,j,&grid,&word,0,'A');
            search(i,j,&grid,&word,0,'Q');
        }
    }
    cout<<count<<endl;
}