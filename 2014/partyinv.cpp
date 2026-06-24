#include <iostream>
#include <vector>
#include <list>
using namespace std;
int main(){
    int k,m;
    cin>>k>>m;
    list<int> number; // i hate linked list i hate linked list
    for (int i=0;i<k;i++){
        number.push_back(i);
    }
    for (int i=0;i<m;i++){
        int removal;
        cin>>removal;
        list<int>::iterator it=number.begin();
        int ns = number.size(); // IT IS MY PROGRAM AND I GET TO CAUSE UNDEFINED BEHAVIOR IF I WANT TO
        for (int n=0;n<ns;n++){
            if ((n+1)%removal==0){
                it = number.erase(it); // IT IS MY PROGRAM AND I GET TO CAUSE UNDEFINED BEHAVIOR IF I WANT TO
            } else{
                it++;
            }
        }
    }
    for (int i:number){
        cout<<i+1<<endl;
    }
}

// every program needs a funny comment at the end