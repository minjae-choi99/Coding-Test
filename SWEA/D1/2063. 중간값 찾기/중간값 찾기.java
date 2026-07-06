import java.io.*;
import java.util.*;


public class Solution {

	public static void main(String[] args) {
		Scanner sc = new Scanner(System.in);
		int N = sc.nextInt();
		int[] data = new int[N];
		for (int i=0; i<N;i++) {
			data[i] = sc.nextInt();
		}

		// 오름차순
		Arrays.sort(data);
		
		System.out.println(data[N/2]);		 
	}

}
