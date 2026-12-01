#include <iostream>

using namespace std;

void PrintNLines(int nrow){
    for (int i=0;i<nrow;i++){
        cout<<"12345^&*()_"<<endl;
    }
}


int main() {
    int N;
    cin >> N;

    // Please write your code here.
    PrintNLines(N);

    return 0;
}