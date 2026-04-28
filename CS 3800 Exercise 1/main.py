class Node:
    def __init__(self,student_name,GPA):
        self.student_name = student_name
        self.GPA = GPA
        self.next = None

    def getStudentname(self):
        return self.student_name
        
    def getGPA(self):
        return self.GPA

    def getNext(self):
        return self.next

    def setData(self,newdata):
        self.data = newdata

    def setNext(self,newnext):
        self.next = newnext
        
        
class UnorderedList:
    def __init__(self):
        self.head = None
        
    def add(self,student_name,GPA):
        temp = Node(student_name,GPA)
        temp.setNext(self.head)
        self.head = temp
    
    def size(self):
        current = self.head
        count = 0
        while current != None:
            count = count + 1
            current = current.getNext()
    
        return count
    
    def search(self,student_name):
        current = self.head
        found = False
        while current != None and not found:
            if current.getData() == item:
                found = True
            else:
                current = current.getNext()
    
        return found
    
    def remove(self,student_name,GPA):
        current = self.head
        previous = None
        found = False
        while not found:
            if current.getData() == item:
                found = True
            else:
                previous = current
                current = current.getNext()
    
        if previous == None:
            self.head = current.getNext()
        else:
            previous.setNext(current.getNext())

sel = 0 
allStudents = UnorderedList()
while sel != 6:
    print("1 - Insert Student")
    print("2 - Print the list")
    print("3 - Search by name")
    print("4 - Delete by name")
    print("5 - Delete by GPA")
    print("6 - Exit")
    sel = int(input("Hello! What do you want to do: "))
    if sel == 1:
        student_name = input("What is the student's name: ")
        GPA = float(input("What is their GPA: "))
    elif sel == 2:
        print(allStudents)
    elif sel == 3:
        delete_student = input("What student are you looking for: ")
    elif sel == 4:
        delete_student = input("What student do you want to delete: ")
    elif sel == 5:
        delete_GPA = input("What GPA do you want to delete: ")
    else:
        print("See ya!")
