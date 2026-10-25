# include <iostream>
# include <vector>

using namespace std;
int H, W, N;
char map[20][20];
char Cmd[100];
int dy[4] = { -1, 1, 0, 0 };
int dx[4] = { 0,0,-1,1 };

struct Tank {
	int row;
	int col;
	int state;
};

Tank tank;

void Do(char command) {

	// ========== // 
	// Up / Down / Left / Right

	// Up
	if (command == 'U') {
		int x = tank.col;
		int y = tank.row;
		// 1. 전차가 바라보는 방향을 위쪽으로 바꾸기
		tank.state = 0;
		map[y][x] = '^';
		int nx = x + dx[tank.state];
		int ny = y + dy[tank.state];

		// 2. 한 칸 위의 칸이 평지라면 그 칸으로 이동
		if (nx < 0 or nx >= W or ny < 0 or ny >= H) { return; }
		if (map[ny][nx] == '.') {
			tank.row = ny; tank.col = nx;
			map[ny][nx] = '^';
			map[y][x] = '.';
		}
	}
	// Down
	else if (command == 'D') {
		int x = tank.col;
		int y = tank.row;
		// 1. 전차가 바라보는 방향을 아래쪽으로 바꾸기
		tank.state = 1;
		map[y][x] = 'v';
		int nx = x + dx[tank.state];
		int ny = y + dy[tank.state];

		// 2. 한 칸 위의 칸이 평지라면 그 칸으로 이동
		if (nx < 0 or nx >= W or ny < 0 or ny >= H) { return; }
		if (map[ny][nx] == '.') {
			tank.row = ny; tank.col = nx;
			map[ny][nx] = 'v';
			map[y][x] = '.';
		}
	}

	else if (command == 'L') {
		int x = tank.col;
		int y = tank.row;
		// 1. 전차가 바라보는 방향을 왼쪽으로 바꾸기
		tank.state = 2;
		map[y][x] = '<';
		int nx = x + dx[tank.state];
		int ny = y + dy[tank.state];

		// 2. 한 칸 위의 칸이 평지라면 그 칸으로 이동
		if (nx < 0 or nx >= W or ny < 0 or ny >= H) { return; }
		if (map[ny][nx] == '.') {
			tank.row = ny; tank.col = nx;
			map[ny][nx] = '<';
			map[y][x] = '.';
		}
	}
	else if (command == 'R') {
		int x = tank.col;
		int y = tank.row;
		// 1. 전차가 바라보는 방향을 오른쪽으로 바꾸기
		tank.state = 3;
		map[y][x] = '>';
		int nx = x + dx[tank.state];
		int ny = y + dy[tank.state];

		// 2. 한 칸 위의 칸이 평지라면 그 칸으로 이동
		if (nx < 0 or nx >= W or ny < 0 or ny >= H) { return; }
		if (map[ny][nx] == '.') {
			tank.row = ny; tank.col = nx;
			map[ny][nx] = '>';
			map[y][x] = '.';
		}
	}

	// ========== // 
	// Shoot : 전차가 현재 바라보고 있는 방향으로 포탄 발사.
	if (command == 'S') {
		int x = tank.col;
		int y = tank.row;
		int dir = tank.state;

		int nx = x + dx[dir];
		int ny = y + dy[dir];
		while (true) {
			// 주어진 도메인을 벗어나는 가?
			if (nx < 0 or nx >= W or ny < 0 or ny >= H) { break; }
			// 강철로 만들어진 벽 => 아무일도 일어나지 않음
			if (map[ny][nx] == '#') { break; }
			// 벽돌로 만들어진 벽 => 벽은 파괴되고 평지가 됨
			else if (map[ny][nx] == '*') {
				map[ny][nx] = '.';
				break;
			}
			else {
				nx += dx[dir];
				ny += dy[dir];
			}
		}
	}
}

int main() {
	int T;
	cin >> T;
	for (int tc = 1; tc <= T; tc++) {
		cin >> H >> W;
		// ===========  //  
		// Input
		for (int h = 0; h < H; h++) {
			for (int w = 0; w < W; w++) {
				cin >> map[h][w];
				if (map[h][w] == '<' || map[h][w] == '>' || map[h][w] == '^' || map[h][w] == 'v') {
					tank.row = h;
					tank.col = w;
					if (map[h][w] == '^') { tank.state = 0; }
					else if (map[h][w] == 'v') { tank.state = 1; }
					else if (map[h][w] == '<') { tank.state = 2; }
					else if (map[h][w] == '>') { tank.state = 3; }

				}
			}
		}
		cin >> N;  // 입력을 넣을 개수
		for (int i = 0; i < N; i++) {
			cin >> Cmd[i];
		}
		// ===========  //  
		for (int i = 0; i < N; i++) {
			char cmd = Cmd[i];
			Do(cmd);
		}

		cout << "#" << tc << " ";
		for (int h = 0; h < H; h++) {
			for (int w = 0; w < W; w++) {
				cout << map[h][w];
			}
			cout << endl;
		}

	}

}