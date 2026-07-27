import numpy as np

data = np.array([])
def load_data(text):
    try:
        data = np.loadtxt(text,delimiter=",")
        return data
    except FileNotFoundError:
        print("This FILE doesn't exist\n")
    except ValueError:
        print("The file is not in the correct format\n")
def input_taker(shapes):
    if len(shapes) == 1:
        arr = list(map(int,input().split()))
        arr = np.array(arr)
        if arr.shape[0] != shapes[0]:
            print("The shape of the matrix is not equal to the input shape\n")
            return input_taker(shapes)
        return arr
    elif len(shapes) == 2:
        collect = []
        for _ in range(shapes[0]):
            arr = list(map(int,input().split()))
            if len(arr) != shapes[1]:
                print("The shape of the matrix is not equal to the input shape\n")
                return input_taker(shapes)
            collect.append(arr)
        final = np.array(collect)
        return final
    raise ValueError("Shape must contain 1 or 2 dimensions.")

def advance_array_manipulation(arr):
    print("Advanced Array Manipulation\n")
    try:
        user = int(input("1. Reshape\n2. Transpose\n3. Flatten\n4. Stack\n5. Slice\n6. Concatenate\n7. Exit\nPlease enter your choice: "))
        if user == 1:
            try:
                new_shape = tuple(map(int,input("Enter the new shape (e.g., 2 3 for a 2x3 matrix): ").split()))
                reshaped_arr = arr.reshape(new_shape)
                return reshaped_arr
            except ValueError:
                print("Invalid shape provided.\n")
        elif user == 2:
            transposed_arr = arr.T
            return transposed_arr
        elif user == 3:
            flattened_arr = arr.flatten()
            return flattened_arr
        elif user == 4:
            try:
                arr2 = input_taker(tuple(map(int,input("Enter the shape of the second array (e.g., 2 3 for a 2x3 matrix): ").split())))
                stacked_arr = np.vstack((arr, arr2))
                return stacked_arr
            except ValueError:
                print("Invalid shape provided for the second array.\n")
        elif user == 5:
            try:
                start = int(input("Enter the start index for slicing: "))
                end = int(input("Enter the end index for slicing: "))
                sliced_arr = arr[start:end]
                return sliced_arr
            except ValueError:
                print("Invalid indices provided for slicing.\n")
        elif user == 6:
            try:
                arr2 = input_taker(tuple(map(int,input("Enter the shape of the second array (e.g., 2 3 for a 2x3 matrix): ").split())))
                concatenated_arr = np.concatenate((arr, arr2), axis=0)
                return concatenated_arr
            except ValueError:
                print("Invalid shape provided for the second array.\n")
        elif user == 7:
            return
        else:
            print("Please enter a valid option\n")
    except ValueError:
        print("Please enter a valid option\n")

def statistical_analysis(arr):
    print(f"Mean: {np.mean(arr)}\n")
    print(f"Standard Deviation: {np.std(arr)}\n")
    print(f"Variance: {np.var(arr)}\n")
    print(f"Median: {np.median(arr)}\n")
    print(f"Minimum: {np.min(arr)}\n")
    print(f"Maximum: {np.max(arr)}\n")
def linear_algebra_operations(arr, arr2):
    print("Linear Algebra Operations\n")
    try:
        user = int(input("1. Matrix Multiplication\n2. Determinant\n3. Eigenvalues and Eigenvectors\n4. Inverse\n5. Rank\n6. Exit\nPlease enter your choice: "))
        if user == 1:
            if arr.ndim != 2 or arr2.ndim != 2:
                print("Both inputs must be matrices for multiplication.\n")
                return
            if arr.shape[1] != arr2.shape[0]:
                print("Matrix multiplication is not possible with the given shapes.\n")
                return
            result = np.dot(arr, arr2)
            return result
        elif user == 2:
            if arr.ndim != 2 or arr.shape[0] != arr.shape[1]:
                print("Determinant can only be calculated for square matrices.\n")
                return
            result = np.linalg.det(arr)
            return result
        elif user == 3:
            result = np.linalg.eig(arr)
            return result
        elif user == 4:
            try:
                print(np.linalg.inv(arr))
            except np.linalg.LinAlgError:
                print("The determinant is zero therefore no inverse possible\n")
        elif user == 5:
            result = np.linalg.matrix_rank(arr)
            return result
        elif user == 6:
            return
    except ValueError:
        print("Please enter a valid option\n")

def numerical_computations(arr):
    pass
    

def mathematical_calculations(arr):
    pass

def population_growth(initial,rate,years,step):
    final_year = years/step
    final_year = int(final_year) + 1
    arr = np.zeros((final_year,2))
    index = 1
    index_to_show = 0
    arr[0] = [index_to_show,initial]
    while index<final_year:
        pop = arr[index-1,1] + arr[index-1,1]*rate/100*step
        index_to_show+=step
        arr[index] = [index_to_show,pop]
        index+=1 
    print("Year|Population\n")
    for row in arr:
        print(f" {int(row[0])}|{row[1]:.2f}")
    final = arr[-1,-1]
    max_pop = np.max(arr[:,1])
    min_pop = np.min(arr[:,1])
    print(f"Final Population: {final}\n")
    print(f"Maximum Population: {max_pop}\n")
    print(f"Minimum Population: {min_pop}\n")
    print(f"No. of Steps = {final_year-1}")

def multidim_array_operations(arr):
    print("Multidimensional Array Operations\n")
    try:
        user = int(input("1. Axis-wise Sum\n2. Axis Wise mean\n3. Row operations\n4. Column Operation\n5. Expanding Dimensions\n6. Exit\nPlease enter your choice: "))

    except ValueError:
        print("Please enter a valid option\n")