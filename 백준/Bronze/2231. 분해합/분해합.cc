/*
1. 아이디어
N의 분해합은 N과 N을 이루는 각 자릿수의 합
ex) 256의 분해합 = 256 + 2 + 5 + 6 = 269

1) 나누는 수를 10으로 나눠가며 몫으로 자릿수 찾기
1,000,000 -> 100,000 -> 10,000 -> ...

2) while문을 돌면서 몫이 0인 경우 continue
*/

#include <iostream>
#include <vector>
#include <algorithm>
#include <string>
using namespace std;

/* ==================== 기존 코드 ====================

int main() {
    int N;
    cin >> N;
    int quo;

    for (int i = 1; i < N; i++) {
        int divisor = 1000000; // 나누는 수
        int num = i; // 자릿수 추출을 위한 변수
        int sum = i; // 분해합

        while (divisor != 0) {
            quo = num / divisor; // 자릿수
            num %= divisor;
            divisor /= 10; // 다음 자릿수 찾기

            if (quo == 0) {
                continue;
            }

            sum += quo;
        }

        if (sum == N) {
            cout << i;
            return 0;
        }
    }

    cout << 0;
    return 0;
}

===================================================== */


/* ==================== 개선 코드 ====================

1. 탐색 범위 최적화
   - 각 자릿수의 최댓값은 9
   - N이 d자리 수라면 각 자릿수 합은 최대 9*d
   - 따라서 N - 9*d부터 탐색하면 충분함

2. 자릿수 추출 방식 개선
   - 기존: 가장 큰 자릿수부터 추출
   - 개선: 일의 자리부터 추출(num % 10)
   - divisor, quo 및 continue 조건 불필요

3. 시간 복잡도
   - 기존: O(N * log N)
   - 개선: O((log N)^2)
   - 최대 탐색 후보: 999,999개 -> 63개

===================================================== */

int main() {
    int N;
    cin >> N;

    // 개선 1: 자릿수를 이용하여 탐색 범위 제한
    int digit = to_string(N).size();
    int start = max(1, N - 9 * digit);

    for (int i = start; i < N; i++) {
        int num = i;
        int sum = i;

        // 개선 2: 일의 자리부터 자릿수 추출
        while (num > 0) {
            sum += num % 10; // 일의 자리 더하기
            num /= 10;      // 일의 자리 제거
        }

        // 가장 작은 생성자를 찾으면 종료
        if (sum == N) {
            cout << i;
            return 0;
        }
    }

    // 생성자가 없는 경우
    cout << 0;

    return 0;
}