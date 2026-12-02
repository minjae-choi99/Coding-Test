#include <iostream>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;

int n, k;
string t;
string str[100];

bool Check_K(string input) {
    int size5t = t.size();
    for (int i = 0; i < size5t; i++) {
        if (input[i] != t[i]) {
            return false;
        }
    }
    return true;
}

int main() {
    cin >> n >> k >> t;

    for (int i = 0; i < n; i++) {
        cin >> str[i];
    }

    // Please write your code here.
    vector<string> arr;
    for (int i = 0; i < n; i++) {
        if (Check_K(str[i])) {
            arr.push_back(str[i]);
        }
    }
    sort(arr.begin(), arr.end());
    cout<<arr[k-1];

    return 0;
}
