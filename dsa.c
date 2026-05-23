#include <stdio.h>
#include <stdlib.h>
// Inserting a node at the beginning
typedef struct Node{
    int data;
    struct Node* link;
} Node;
Node* head;//global variable can be accesses anywhere

void Insert(int x){ 
    Node* temp = (Node*)malloc(sizeof(Node));
    temp->data = x;
    temp->link = head;
    head = temp; 
}

void Print(){
    Node* current = head;
    printf("The list is: ");
    while (current != NULL)
    {
        printf("%d ", current->data);
        current = current->link;
    }
    printf("\n"); 
}

int main(){
    head = NULL;
    printf("How many numbers do you want\n");
    int i, n, x;
    scanf("%d", &n);
    for ( i = 0; i < n; i++)
    {
        printf("Enter the number\n");
        scanf("%d", &x);
        Insert(x);
        Print();
    } 
}


//Inserting a node at the nth position
/*typedef struct Node{
    int data;
    Node* link;
} Node;

Node* head;
void Insert(int data, int n);
void Print();
int main(){
    head = NULL;
    Insert(2, 1);
    Insert(3,2);

}*/

// Delete a node at nth position
// Reverse a linked list-iterative method

// STACKS
//push(), //pop(), top(), IsEmpty()
//Applications : Function Calls/Recursions, perform undo operations

//Implementation of Stacks (Arrays, Linked lists)
// Array Implementations
 