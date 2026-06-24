#include <iostream>
#include <vector>
#include <unordered_map>
using namespace std;

typedef char RULETYPE;
#define SEPERATE 0
#define TOGETHER 1
class Rule{
    public:
    RULETYPE type;
    string per1;
    string per2;
    Rule() = default;
    Rule(RULETYPE type, string per1, string per2){
        this->type = type;
        this->per1 = per1;
        this->per2 = per2;
    }
};

int main(){
    unsigned int violated = 0;

    unsigned int rult;
    unsigned int ruls;
    unsigned int rulesize;

    vector<Rule> rules;
    unordered_map<string,unsigned int> people;

    cin >> rult;
    cin.ignore();
    rulesize+=rult;
    rules.reserve(rulesize);
    for (int i=0;i<rult;i++){
        Rule rule;
        string p1p2;
        getline(cin,p1p2);
        int sidx = p1p2.find(' ');
        rule.per1 = p1p2.substr(0,sidx);
        rule.per2 = p1p2.substr(sidx+1);
        rule.type = TOGETHER;
        rules.push_back(rule);
    }

    cin >> ruls;
    cin.ignore();
    rulesize += ruls;
    rules.reserve(rulesize);
    for (int i = 0; i < ruls; i++){
        Rule rule;
        string p1p2;
        getline(cin, p1p2);
        int sidx = p1p2.find(' ');
        rule.per1 = p1p2.substr(0, sidx);
        rule.per2 = p1p2.substr(sidx + 1);
        rule.type = SEPERATE;
        rules.push_back(rule);
    }

    unsigned int peoplen;
    cin >> peoplen;
    cin.ignore();
    people.reserve(peoplen);
    for (int i=0;i<peoplen;i++){
        string group;
        getline(cin,group);

        string person;
        for (int s=0;s<group.size();s++){
            if (group[s]==' '){
                people[person] = i;
                person = "";
            }
            else{
                person += group[s];
            }
        }
        people[person] = i;
    }

    for (const Rule &rule : rules){
        if (rule.type == TOGETHER){
            if (people[rule.per1] != people[rule.per2]){
                violated++;
            }
        }
        else{
            if (people[rule.per1] == people[rule.per2]){
                violated++;
            }
        }
    }
    cout << violated << endl;
}