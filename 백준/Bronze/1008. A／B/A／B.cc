#include<iostream>
using namespace std;
int main() {
	int a, b;
	scanf("%d %d", &a, &b);
	printf("%.32lf", double(a) / (double)b);
}