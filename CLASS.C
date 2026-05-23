#include <stdio.h>
#include <stdlib.h>
//Inserting a node at the nth position
typedef struct Node{
    int data;
    Node* link;
} Node;

Node* head;
void Insert(int data, int n){
    Node* temp1 = (Node*)malloc(sizeof(Node));
    temp1->data = data;
    temp1->link = NULL;
}
void Print(){
Node* current = head;
    while (current != NULL)
    {
        printf("%d ", current->data);
        current = current->link;
    }
    printf("\n");
}
int main(){
    head = NULL;
    Insert(2,1); // list: 2
    Insert(3,2); // list: 2,3
    Insert(4,1); // list: 4,2,3
    Insert(5,2); // list: 4,5,2,3
    Print();
}