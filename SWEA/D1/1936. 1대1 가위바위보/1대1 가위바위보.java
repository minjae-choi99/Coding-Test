/*
[난이도 하] SW 비전공 필수 > 1대1 가위바위보(D1)
*/

import java.io.*;
import java.util.*;

public class Solution {

	public static void main(String[] args) {
		Scanner sc = new Scanner(System.in);
		int A = sc.nextInt();
		int B = sc.nextInt();
		
		// 가위는 1, 바위는 2, 보는 3
		if (A > B) {
			System.out.println("A");
		}
		else {
			System.out.println("B");
		}
	}
}
