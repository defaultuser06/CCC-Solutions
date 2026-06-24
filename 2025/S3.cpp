#define _GLIBCXX_DEBUG
#include <bits/stdc++.h>
using namespace std;
#define int long long
int Ac(multiset<int>& x,multiset<int>::reverse_iterator r){
    if (r!=x.rend()){
        return *r;
    } else{
        return -1;
    }
}
signed main(){
    int n,m,q;
    cin>>n>>m>>q;
    vector<multiset<int>> colp(m);
    vector<int> pencol(n);
    vector<int> penpty(n);
    multiset<int> secptn; // For each color, the prettiness of the second most pretty pen.
    multiset<int> ptn; // For each color, the prettiness of the best pen.
    for (int i=0;i<n;i++){
        int c,p;
        cin>>c>>p;
        colp[c-1].insert(p);
        pencol[i]=c-1;
        penpty[i]=p;
    }
    int total = 0;
    int minpt = 0x7FFFFFFF;
    int maxsecpt = 0;
    for (int col=0;col<m;col++){
        multiset<int> a = colp[col];
        auto upt = a.rbegin();
        int maxv = *upt;
        total+=maxv;
        minpt = min(minpt,maxv);
        // // printf("color %d max %d\n",col,maxv);
        if (a.size()>=2){
            // Find second element
            maxsecpt = max(maxsecpt,*(++upt));
            // // printf("second max of %d is %d\n",col,*upt);
        }
        // printf("color %d has %d elements\n",col,colp[col].size());
        ptn.insert(*colp[col].rbegin()); // Add best for this color
        secptn.insert(Ac(colp[col],++colp[col].rbegin())); // Add second best for this color
    }
    if (maxsecpt>minpt){
        cout<<total-minpt+maxsecpt<<"\n";
    } else{
        cout<<total<<"\n";
    }
    for (int z=0;z<q;z++){
        int op,i,x;
        cin>>op>>i>>x;
        i--;
        if (op==1){
            x--;
            // Color change pen {i} to {x}
            int pci = pencol[i]; // Color of pen {i}
            total-=*colp[pci].rbegin(); // Remove best of color {pci}
            ptn.erase(ptn.find(*colp[pci].rbegin())); // Remove best pen
            secptn.erase(secptn.find(Ac(colp[pci],++colp[pci].rbegin()))); // Remove second most pretty pen
            colp[pci].erase(colp[pci].find(penpty[i])); // Remove this pen

            total+=*colp[pci].rbegin(); // Recalculate best pen
            ptn.insert(*colp[pci].rbegin()); // Insert most pretty pen
            secptn.insert(Ac(colp[pci],++colp[pci].rbegin())); // Insert second most pretty pen
            // printf("Best of color %d is now %d\n",pci,*colp[pci].rbegin());
            // printf("Second-Best of color %d is now %d\n",pci,Ac(colp[pci],++colp[pci].rbegin()));
            // Recalculate the second most pretty pen in color {pci}
            
            total-=*colp[x].rbegin(); // Remove best of color {x}
            ptn.erase(ptn.find(*colp[x].rbegin())); // Remove most pretty pen
            secptn.erase(secptn.find(Ac(colp[x],++colp[x].rbegin()))); // Remove second most pretty pen
            colp[x].insert(penpty[i]); // Add pt of this pen
            total+=*colp[x].rbegin(); // Recalculate best color
            ptn.insert(*colp[x].rbegin()); // Insert best pen
            secptn.insert(Ac(colp[x],++colp[x].rbegin())); // Insert second best pen
            pencol[i] = x; // Update pen color
            // printf("Best of color %d is now %d\n",x,*colp[x].rbegin());
            // printf("Second-Best of color %d is now %d\n",x,Ac(colp[x],++colp[x].rbegin()));
            cout<<max(total-*ptn.begin()+*secptn.rbegin(),total)<<"\n";
        }
        if (op==2){
            // Prettiness change of pen {i} to {x}
            int pci = pencol[i]; // Color of pen {i}
            total-=*colp[pci].rbegin(); // Remove this color
            ptn.erase(ptn.find(*colp[pci].rbegin())); // Remove best pen
            secptn.erase(secptn.find(Ac(colp[pci],++colp[pci].rbegin()))); // Remove second best pen
            colp[pci].erase(colp[pci].find(penpty[i])); // Remove this pen
            colp[pci].insert(x); // New prettiness
            total+=*colp[pci].rbegin(); // Recalculate best pen of {pci}
            ptn.insert(*colp[pci].rbegin()); // Insert best pen
            secptn.insert(Ac(colp[pci],++colp[pci].rbegin()));
            // printf("Best of color %d is now %d\n",pci,*colp[pci].rbegin());
            // printf("Second-Best of color %d is now %d\n",pci,Ac(colp[pci],++colp[pci].rbegin()));
            penpty[i] = x; // Update pen prettiness
            // printf("Worst best pen for is %d\n",*ptn.begin());
            // printf("Best second pen for is %d\n",*secptn.rbegin());
            cout<<max(total-*ptn.begin()+*secptn.rbegin(),total)<<"\n";
        }
    }
}

// 1: 10,20
// 2: 30

// 1: 20
// 2: 30 10

// 1: 20
// 2: 30 25

// How to ensure minimum used pen prettiness and second maximum pen prettiness is updated?