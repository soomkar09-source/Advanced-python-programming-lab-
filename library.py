class Library:
    def __init__(self):
        self.books=[] 
                
# creating function to add books        
    
    def decorator_demo(func):
      def wrapper(self):
        print("MIT ADT UNIVERSITY")
        func(self)
      return wrapper
    
    def add_book(self,book):
        self.books.append(book)
        
    def register_patron(self,roll_no):
        self.patrons.append(roll_no)    
        
#creating function to borrow books or to show if book is avaible        
    def borrow_book(self,book):
        if book in self.books:   #checking if book is in self.book or not
            self.books.remove(book) #if condition satisfies then it will remove the book 
            print("BOOK IS BORROWED") #and print that book is borrowed
        else:  #otherwise
            print("BOOK IS NOT AVAILABLE") #it will print book is not available
            
    def return_book(self,book):
        self.books.append(book)
        print("BOOK IS RETURNED")
        
    def display_books(self):
        print("available book",self.books)
        
    def display_patrons(self):
        print("PATRON ROLL NUMBERS:", self.patrons)
                
#lib=Library()

n=int(input("ENTER NUMBER OF BOOKS:"))                              
for i in range(n):
    book=input("ENTER NAME OF BOOK:")
    lib.add_book(book)
    
m=int(input("HOW MANY PATRONS DO YOU WANT TO REGISTER?"))
for i in range(m):
    roll_no=int    
    
while True:
    print("\n1 DISPLAY BOOKS")
    print("2 BORROW BOOK")
    print("3 RETURN BOOK")
    print("4 EXIT")
    
    choice=int(input("ENTER YOUR CHOICE:"))
    
    if choice==1:
        lib.display_books()
        
    elif choice==2:
        book=input("ENTER BOOK TO BORROW:")
        lib.borrow_book(book)
        
    elif choice==3:
        book=input("ENTER BOOK TO RETURN:")
        lib.return_book(book) 
        
    elif choice==4:
        print("THANK YOU...\nEXITINGGG")
        break
    
    else:
        print("INVALID CHOICE") 
