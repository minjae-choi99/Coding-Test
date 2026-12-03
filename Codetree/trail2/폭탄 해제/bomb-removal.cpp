#include <iostream>
#include <string>

using namespace std;

string unlock_code;
char wire_color;
int seconds;

class BOMB {
    public:
        string unlock_code;
        char wire_color;
        int seconds;

    BOMB(string unlock_code, char wire_color, int seconds) {
        this->unlock_code = unlock_code;
        this->wire_color = wire_color;
        this->seconds = seconds;
    }
};

int main() {
    cin >> unlock_code >> wire_color >> seconds;

    // Please write your code here.
    BOMB bomb = {unlock_code, wire_color, seconds};
    cout << "code : " << bomb.unlock_code << endl;
    cout << "color : " << bomb.wire_color << endl;
    cout << "second : " << bomb.seconds;

    return 0;
}
