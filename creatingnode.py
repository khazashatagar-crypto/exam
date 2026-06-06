class node:
    def __init__(self,value=None):
        self.value=value
        self.next=None
class singlylinkedlist:
    def __init__(self):
        self.head=None
        self.head=None
    def defBeg(self):
        if (self.head==None):
            return
        elif(self.head.next==self.tail.next):
            self.head=self.tail=None
            return
        elif(self.head is not None):
            temp_node=self.head
            self.head=self.head.next
            temp_node=None
            return
    def  atBeg(self,value):
        new_node=node(value)
        if self.head is None:
            self.head=new_node
            self.tail=new_node
        else:
            new_node.next=self.head
            self.head=new_node
    def printlist(self):
        node_print=self.head
        while node_print is not None:
            print(node_print.value)
            node_print=node_print.next
    def delend(self):
        if(self.head==None):
            return
        elif(self.head.next==self.tail.next):
            self.head=self.tail=None
            return
        else:
            temp_node=self.head
            while(temp_node.next is not self.tail):
                temp_node=temp_node.next
            self.tail=temp_node
            temp_node.next=None
            return

    def SearchList(self,value):
        position=0
        found=0
        if self.head is None:
            print("the linkedlist dose not exist")
        else:
            temp_node=self.head
            while temp_node is not None:
                position=position+1
                if temp_node.value==value:
                    print("element found at",position)
                    found=1
                temp_node=temp_node.next
                if found==0:
                    print("the required element not exist")
                sll=Singlylinkedlist()
                sll.Searchlist(7)
sll=singlylinkedlist()
sll.defBeg()
sll.atBeg(10)
sll.atBeg(20)
sll.atBeg(30)
sll.printlist()
sll.defBeg()
print(":aftrewr")
sll.printlist()
sll.delend()
print(":aftre 2")
sll.printlist()