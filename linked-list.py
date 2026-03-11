# Node Class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Insert Node at the Beginning


def insertNodeAtTheBeginning(data):
    global head
    newNode = Node(data)

    if (head == None):
        head = newNode
    else:
        newNode.next = head
        head = newNode

# Insert Node at the End


def insertNodeAtTheEnd(data):
    global head
    newNode = Node(data)

    if (head == None):
        head = newNode
    else:
        current = head
        while (current.next != None):
            current = current.next
        current.next = newNode


# TraverseLinked
def traverseLinkedList():
    current = head
    while (current):
        print(current.data, end=" -> ")
        current = current.next


# Insert Node After Given Node
def insertNodeAtTheGivenNode(data, node):
    global head
    newNode = Node(data)

    if (head == None):
        head = newNode
    else:
        current = head.next
        prev = head

        while (prev.data != node):
            prev = current
            current = current.next

            if (current == None):
                print('The node does not exist')
                return

    newNode.next = current
    prev.next = newNode


node1 = Node('Buksan mo by Willie Revillame')
head = node1

insertNodeAtTheBeginning('Ale by The Bloomfields')
insertNodeAtTheBeginning('Runaway by Aurora')
insertNodeAtTheBeginning('Always Forever by Cults')
insertNodeAtTheBeginning('Tingin by Cup of Joe')
insertNodeAtTheBeginning('Sino by Unique Salonga')
insertNodeAtTheBeginning('Summer Song by Silent Sanctuary')
insertNodeAtTheEnd('Ikot by Over October')
insertNodeAtTheEnd('Kalapastangan by Fitterkarma')
insertNodeAtTheEnd('Inner Child by Toneejay')
insertNodeAtTheEnd('Sports by Beach Bunny')
insertNodeAtTheEnd('The Fate of Ophelia by Taylor Swift')
insertNodeAtTheEnd('Nandito Ako by Ogie Alcasid')
insertNodeAtTheEnd('14 by Silent Sanctuary')
insertNodeAtTheGivenNode('Multo by Cup of Joe', 'Tingin by Cup of Joe')
insertNodeAtTheGivenNode('Love Story by Taylor Swift', 'Tingin by Cup of Joe')
insertNodeAtTheGivenNode('Dandelions by Ruth B.', 'Tingin by Cup of Joe')
insertNodeAtTheGivenNode('Cloud 9 by Beach Bunny', 'Inner Child by Toneejay')
insertNodeAtTheGivenNode('Sulitin by Guddhist Gunatita',
                         'Cloud 9 by Beach Bunny')

traverseLinkedList()
