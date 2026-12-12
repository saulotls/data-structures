#mini-heap to simulate a process manager
#the lower the priority, the higher
#put the lower in the root, take it off
#then put put the last node in it's place
#fix down comparing prioritys

#todo
    #fix down

class Node:
    def __init__(self, identifier, priority):
        self.identifier = identifier
        self.priority = priority #priority
        self.left = None
        self.right = None
        self.father = None

class QNode:
    def __init__(self, node):
        self.node = node
        self.next = None

class Queue:
    def __init__(self):
        self.front = None

    def enqueue(self, node):
        if self.front is None:
            self.front = node
        else:
            current = self.front
            while current.next:
                current = current.next
            current.next = node
    def dequeue(self):
        if self.front:
            removed = self.front
            self.front = self.front.next
            return removed
        
class MiniHeap:
    def __init__(self):
        self.root = None

    def insert(self, node):
        if self.root == None:
            self.root = node
        else:
            self.insert_subtree(node)
    
    def insert_subtree(self, node):
        last_root = self.last_root()
        if not last_root.left:
            last_root.left = node
        elif not last_root.right: #elif redundant
            last_root.right = node
        node.father = last_root
        self.fix_up(node)

    def fix_up(self, node): #if father's priority > son's, change. Recursive
        if node.father:
            if node.priority < node.father.priority:
                temp_son = Node(node.father.identifier, node.father.priority)
                #exchange
                node.father.identifier = node.identifier
                node.father.priority = node.priority
                node.identifier = temp_son.identifier
                node.priority = temp_son.priority
                self.fix_up(node.father)

    def last_root(self): #find last element in Heap
        queue = Queue()
        queue.enqueue(QNode(self.root))
        #search for a root with an empty slot in the heap, lvl by lvl
        while 1:
            temp_root = (queue.dequeue()).node
            if temp_root.left:
                queue.enqueue(QNode(temp_root.left))
                if temp_root.right:
                    queue.enqueue(QNode(temp_root.right))
                else: #empty slot right
                    return temp_root
            else: #empty slot left
                return temp_root
            
    def last_node(self): #find last element in Heap
        queue = Queue()
        queue.enqueue(QNode(self.root))
        #search for the last node in the heap, lvl by lvl
        while 1:
            temp_root = (queue.dequeue()).node
            if temp_root.left:
                queue.enqueue(QNode(temp_root.left))
                if temp_root.right:
                    queue.enqueue(QNode(temp_root.right))
                else: #end of heap
                    back = queue.front
                    while back.next:
                        back = back.next
                    return back.node
            else: #end of heap
                back = queue.front
                while back.next:
                    back = back.next
                return back.node
            
    def change_root(self):
        last_node = self.last_node()
        identifier = last_node.identifier
        priority = last_node.priority
        #pop last node from heap
        if last_node.father.right == last_node:
            last_node.father.right = None
        elif last_node.father.left == last_node: #elif redundant
            last_node.father.left = None
        #exchange
        self.root.identifier = identifier
        self.root.priority = priority

    #if son's priority (wich one(left/right)) < father's, change. Recursive
    def fix_down(self, root):
        if root.left:
            if root.right:
                if root.priority > root.left.priority or root.priority > root.right.priority:
                    if root.left.priority < root.right.priority:
                        minor = root.left
                    else:
                        minor = root.right
                    temp_father = Node(root.identifier, root.priority)
                    root.identifier = minor.identifier
                    root.priority = minor.priority
                    minor.identifier = temp_father.identifier
                    minor.priority = temp_father.priority
                    self.fix_down(minor)
            elif root.priority > root.left.priority:
                minor = root.left
                temp_father = Node(root.identifier, root.priority)
                root.identifier = minor.identifier
                root.priority = minor.priority
                minor.identifier = temp_father.identifier
                minor.priority = temp_father.priority
                self.fix_down(minor)

    def preorder(self, root):
        if root:
            print(f'{root.identifier}', end=" ")
            self.preorder(root.left)
            self.preorder(root.right)

#main
num_lines, frequency  = map(int, input().split())
heap = MiniHeap()
count = 0
for i in range(num_lines):
    identifier, priority = input().split()
    node = Node(identifier, int(priority))
    count += 1
    heap.insert(node)
    if count == frequency:
        heap.change_root()
        heap.fix_down(heap.root)
        count = 0
heap.preorder(heap.root)