#include <iostream>
#include <cmath>
using namespace std;


int main(){
    int num;
    cin >> num;
    int count = 0;
    for (int i=floor(num/5);i<=ceil(num/4);i++){
        for (int fivc=0;fivc<=i;fivc++){
            if (fivc*5+(i-fivc)*4==num){
                count++;
            }
        }
    }
    cout << count << endl; // why??
}