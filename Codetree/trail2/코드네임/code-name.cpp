# include <iostream>

using namespace std;

class USER {
public:
    char code_name;
    int score;

    USER(char code_name = ' ', int score = 0) {
        this->code_name = code_name;
        this->score = score;
    }
};

int main() {
    int min_val = 1e9;
    int min_idx = 0;

    USER users[5];
    for (int i = 0; i < 5; i++) {
        cin >> users[i].code_name >> users[i].score;
        if (min_val > users[i].score) {
            min_val = users[i].score;
            min_idx = i;
        }
    }

    cout << users[min_idx].code_name << " " << users[min_idx].score;

    return 0;

}
