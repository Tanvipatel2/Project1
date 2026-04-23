import numpy as np

def input_matrix():
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))
    print("Enter elements row-wise:")
    
    elements = []
    for i in range(rows):
        row = list(map(int, input().split()))
        elements.append(row)
    
    return np.array(elements)

print("Matrix Operations Tool")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Transpose")
print("5. Determinant")

choice = int(input("Enter your choice: "))

if choice in [1, 2, 3]:
    print("Enter Matrix A")
    A = input_matrix()
    print("Enter Matrix B")
    B = input_matrix()

if choice == 1:
    print("Result:\n", A + B)

elif choice == 2:
    print("Result:\n", A - B)

elif choice == 3:
    print("Result:\n", np.dot(A, B))

elif choice == 4:
    print("Enter Matrix")
    A = input_matrix()
    print("Transpose:\n", A.T)

elif choice == 5:
    print("Enter Square Matrix")
    A = input_matrix()
    print("Determinant:", np.linalg.det(A))

else:
    print("Invalid Choice")