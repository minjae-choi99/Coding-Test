#include <iostream>
#include <string>
#include <tuple>

using namespace std;

int main() {
    string secret_code;
    char meeting_point;
    int time;

    cin >> secret_code >> meeting_point >> time;

    // Please write your code here.
    tuple<string, char, int> info = make_tuple(secret_code, meeting_point, time);
    cout << "secret code : " << get<0>(info) << endl;
    cout << "meeting point : " << get<1>(info) << endl;
    cout << "time : " << get<2>(info) << endl;

    return 0;
}
