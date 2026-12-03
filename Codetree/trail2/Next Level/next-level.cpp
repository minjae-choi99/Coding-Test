#include <iostream>
#include <string>
#include <tuple>
using namespace std;

string user2_id;
int user2_level;

int main() {
    cin >> user2_id >> user2_level;

    // Please write your code here.
    tuple<string, int> info1 = make_tuple("codetree", 10);
    tuple<string, int> info2 = make_tuple(user2_id, user2_level);

    cout << "user " << get<0>(info1) << " lv " << get<1>(info1) << endl;
    cout << "user " << get<0>(info2) << " lv " << get<1>(info2) << endl;

    return 0;
}
