#include <iostream>
#include <string>
#include <algorithm>

using namespace std;

string word1;
string word2;

int main() {
    cin >> word1;
    cin >> word2;

    // Please write your code here.
    sort(word1.begin(), word1.end());
    sort(word2.begin(), word2.end());
    int len5word1 = word1.size();
    if (len5word1!= word2.size()){
        cout<<"No";
        return 0;
    }
    for (int i=0;i<len5word1;i++){
        if (word1[i] != word2[i]){
            cout<<"No";
            return 0;
        }
    }

    cout<<"Yes";
    return 0;
}
