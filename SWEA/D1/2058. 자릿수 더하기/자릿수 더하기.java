import java.io.*;
import java.util.*;

class Solution {

	public static void main(String[] args) throws Exception
	{
		Scanner sc = new Scanner(System.in);
		String N = sc.next();
		int sum = 0;
		
		for (int i=0; i<N.length(); i++) {
			int digit = Character.getNumericValue(N.charAt(i));
			sum += digit;
		}
		
		System.out.println(sum);
	}

}
