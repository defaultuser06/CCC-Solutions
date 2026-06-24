#include <iostream>
#include <vector>
#include <unordered_map>
#include <cmath>
using namespace std;

struct pair_hash
{
    template <class T1, class T2>
    std::size_t operator()(const std::pair<T1, T2> &p) const
    {
        auto h1 = std::hash<T1>{}(p.first);
        auto h2 = std::hash<T2>{}(p.second);

        // Mainly for demonstration purposes, i.e. works but is overly simple
        // In the real world, use sth. like boost.hash_combine
        return h1 ^ h2;
    }
};

typedef pair<unsigned int, unsigned int> PAIRT; // First: 4, second: 5
typedef unordered_map<PAIRT, bool, pair_hash> DPE;

int main()
{
    vector<DPE> f;
    int num;
    cin >> num;
    vector<DPE> dp_vec{{},{},{},{},{{{4,5},true}},{{{4,5},true}}};
    dp_vec.resize(num + 1);

    for (int i = 6; i <= num; i++)
    {
        for (const auto &it : dp_vec[i - 4])
        {
            PAIRT p = it.first;
            p.first++;
            dp_vec[i][p] = true;
        }
        for (const auto &it : dp_vec[i - 5])
        {
            PAIRT p = it.first;
            p.first++;
            dp_vec[i][p] = true;
        }
    }
    cout << dp_vec[num].size() << endl;
}