import numpy as np

print("==========martrix opeartions==========")
print("=========project by mashal============")

a=np.array([[1,2],[3,4]])
b=np.array([[5,6],[7,8]])

while True:
    print("/n1.addition")
    print("2.subtraction")
    print("3.Multiplication")
    print("4.Transpose")
    print("5.Determinant")
    print("6. Inverse")
    print("7. Exit")
    
    choice=input("Enter the choice:")
    
    
    if choice =="1":
        print("addition:\n",a+b)
        
    elif choice =="2":
        print("subtraction:\n",a-b)
        
    elif choice =="3":
        print("Multiplication:\n", np.dot(A, B))
    
    elif choice =="4":
        print("Transpose:\n", A.T)
        
    elif choice == "5":
        print("Determinant:", np.linalg.det(A))
        
    elif choice =="6":
         print("Inverse:\n", np.linalg.inv(A))
    elif choice =="7":
        print("Thank you for using Matrix System!")
        break
    else:
        print("Invalid Choice!")
        
    
        