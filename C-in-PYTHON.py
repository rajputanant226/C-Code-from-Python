# Python have a module
import subprocess
print("Enter 3 numbers: ")
a,b,c=input().split()
subprocess.run(['./c_code.exe',a,b,c])


                  # C File Program
'''
#include<stdio.h>
int main(int c,char* ar[]){
    int i;
    printf("The Arguments Count: %d",c);
    for(int i=0;i<c;i++){
        printf("\n%d). %s",i,ar[i]);
    }
    printf("\n");
    return 0;
}
'''