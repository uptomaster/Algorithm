#include <iostream>
#include <vector>
#include <cmath>
using namespace std;

int n;
vector<int> col;
int solutionCount = 0;

// 현재 위치에 퀸 배치 가능 여부 검사
bool promising(int row) {
    for(int i = 0; i < row; i++) {
        // 같은 열 검사
        if(col[i] == col[row])
            return false;

        // 대각선 검사
        if(abs(col[i] - col[row]) == abs(i - row))
            return false;
    }
    return true;
}

// N-Queen 함수
void queens(int row) {

    if(row == n) {
        solutionCount++;

        cout << "Solution " << solutionCount << ":\n";

        for(int i = 0; i < n; i++) {
            for(int j = 0; j < n; j++) {
                if(col[i] == j)
                    cout << "Q ";
                else
                    cout << ". ";
            }
            cout << endl;
        }

        cout << endl;
        return;
    }

    for(int j = 0; j < n; j++) {
        col[row] = j;

        if(promising(row))
            queens(row + 1);
    }
}

int main() {

    // n = 4 실행
    cout << "===== N = 4 =====\n\n";

    n = 4;
    col.resize(n);
    solutionCount = 0;

    queens(0);

    cout << "Total Solutions: " << solutionCount << endl;

    // n = 8 실행
    cout << "\n===== N = 8 =====\n\n";

    n = 8;
    col.resize(n);
    solutionCount = 0;

    queens(0);

    cout << "Total Solutions: " << solutionCount << endl;

    return 0;
}