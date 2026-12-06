class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self, data):
        new_node = Node(data)
        self.head = new_node
        self.tail = new_node
        self.size = 1

    def print_list(self):
        aux = self.head
        res = []
        while(aux):
            res.append(str(aux.data))
            aux = aux.next

        print(" -> ".join(res))

    def append(self, data):
        if self.size == 0:
            self.head = new_node
            self.tail = new_node
        else:
            new_node = Node(data)
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self.size += 1


ll = LinkedList(3)
print("Head: ", ll.head.data)
print("Tail: ", ll.tail.data)
print("Size: ", ll.size)
print("=========================")
ll.append(4)
print("Head: ", ll.head.data)
print("Tail: ", ll.tail.data)
print("Size: ", ll.size)
print("=========================")
ll.append(5)
print("Head: ", ll.head.data)
print("Tail: ", ll.tail.data)
print("Size: ", ll.size)
print("=========================")
ll.append(6)
print("Head: ", ll.head.data)
print("Tail: ", ll.tail.data)
print("Size: ", ll.size)
print("=========================")
ll.print_list()
