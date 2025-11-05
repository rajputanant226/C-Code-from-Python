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