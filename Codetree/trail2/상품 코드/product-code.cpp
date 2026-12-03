#include <iostream>
#include <string>

using namespace std;

string product_name;
int product_code;

class PRODUCT {
public:
    string product_name;
    int product_code;

    PRODUCT(string product_name, int product_code) {
        this->product_name = product_name;
        this->product_code = product_code;
    }
};

int main() {
    cin >> product_name >> product_code;

    // Please write your code here.
    PRODUCT product1 = {"codetree", 50};
    PRODUCT product2 = {product_name, product_code};
    cout << "product " << product1.product_code << " is " << product1.product_name << endl;
    cout << "product " << product2.product_code << " is " << product2.product_name << endl;

    return 0;
}
