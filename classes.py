class Students:
    def __init__(self,name,city):
        self.name=name
        self.city=city
        #print(f"{self.name} is from {self.city}")

def main():
    student=get_student()
    print(f"{student.name} is from {student.city}")

def get_student():
    name=input("enter your name")
    house=input("enter your house")
    student=Students(name,house)

    return student
if __name__=="__main__":
    main()