#include <iostream>
#include <unordered_map>
#include <string>
using namespace std;

int main(){
    string needle;
    string haystack;
    getline(cin,needle);
    getline(cin,haystack);

    unordered_map<char,unsigned int> needlecomposition;
    for (const char &i:needle){
        needlecomposition[i]++;
    }

    unordered_map<char,unsigned int> lettercnt;

    for (const char &ltr:haystack.substr(needle.size())){
        lettercnt[ltr]++;
    }

    unordered_map<string,bool> occurances;
    
    int idx = needle.size();
    for (const char &ltr:haystack.substr(needle.size())){
        char prev = haystack[idx-needle.size()];
        if (lettercnt==needlecomposition){
            occurances[haystack.substr(idx-needle.size(),idx)] = true;
        }
        lettercnt[prev]--;
        if (lettercnt[prev]==0)
            lettercnt.erase(prev);
        lettercnt[ltr]++;
        idx++;
    }

    if (lettercnt == needlecomposition){
        occurances[haystack.substr(haystack.size() - needle.size())] = true;
    }
    cout << occurances.size() << endl;
}