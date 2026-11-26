#include <iostream>

int main() {
    constexpr int size = 10;
    int grid[size][size]{};
    int row = 0;
    int col = 0;
    for (int r = 0; r < size; ++r) {
        for (int c = 0; c < size; ++c) {
            std::cin >> grid[r][c];
            if (grid[r][c] == 4) {
                row = r;
                col = c;
            }
        }
    }

    // Directions are clockwise: up, right, down, left.
    constexpr int dr[] = {-1, 0, 1, 0};
    constexpr int dc[] = {0, 1, 0, -1};
    constexpr int turns[] = {1, 0, 3, 2};
    bool visited[size][size][4]{};
    int heading = 0;
    int score = 0;

    while (!visited[row][col][heading]) {
        visited[row][col][heading] = true;
        if (grid[row][col] == 3) {
            std::cout << score - 500 << '\n';
            return 0;
        }
        if (grid[row][col] == 2) {
            score += 2;
            grid[row][col] = 1;
        }

        // Bean removal cannot change movement, so heading and position
        // suffice for cycle detection even when the score changes.
        for (int turn : turns) {
            const int direction = (heading + turn) % 4;
            const int next_row = row + dr[direction];
            const int next_col = col + dc[direction];
            if (next_row >= 0 && next_row < size && next_col >= 0 &&
                next_col < size && grid[next_row][next_col] != 0) {
                row = next_row;
                col = next_col;
                heading = direction;
                break;
            }
        }
    }
    std::cout << "Silly Pacman\n";
}
