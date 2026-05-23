#include <stdio.h>
#include <stdlib.h>
//linked list - Implementation in C/C++
typedef struct Node{
    int data;
    struct Node* link;    
} Node;
int main(){
    //Building the three nodes from the diagram 2 - 4 - 6 - NULL

    //node3 data : 6, link : NULL
    Node* node3 = (Node*)malloc(sizeof(Node));
    node3->data = 6;
    node3->link = NULL;

    //node2 data : 4, link : node 3
    Node* node2 = (Node*)malloc(sizeof(Node));
    node2->data = 4;
    node2->link = node3;

    //node1 data : 2, link : node 2
    Node*node1 = (Node*)malloc(sizeof(Node));
    node1->data = 2;
    node1->link = node2;
    
    Node* head = node1;

    //traverse
    Node*current = head;
    while (current != NULL)
    {
        printf("%d ->", current->data);
        current = current->link;
    }
    printf("NULL\n");
}




//inserting a new node at the tail(end) of an existing linked list
typedef struct Node{
    int data;
    struct Node* link;    
} Node;

int main(){
    // creating the first node, data = 2
    Node* A = NULL; //head pointer
    Node* temp = (Node*)malloc(sizeof(Node));
    temp->data = 2;
    temp->link = NULL;
    A = temp;

    //creating a second node, data = 4
    temp = (Node*)malloc(sizeof(Node));
    temp->data = 4;
    temp->link = NULL;
    
    //finding the tail and attaching new node
    Node* temp1 = A;
    while (temp1->link != NULL)
    {
        temp1 = temp1->link;
    }
    temp1->link = temp; //attach new node at the end 

    //traverse and print
    Node* current = A;
    while (current != NULL)
    {
        printf("%d ->", current->data);
        current = current->link;
    }
    printf("NULL\n");
}


// Inserting a node at the beginning
typedef struct Node{
    int data;
    struct Node* link;
} Node;
 Node* head; //global variable can be accesses anywhere
void Insert(int x){ 
    Node* temp = (Node*)malloc(sizeof(Node));
    temp->data = x;
    temp->link = NULL;
    head = temp; 
}
void Print(){   //traversing i.e going through each in a list
    struct Node* current = head;
    printf("The list is: ");
    while (current != NULL);
    {
        printf("%d", current->data);
        head = current->data;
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


