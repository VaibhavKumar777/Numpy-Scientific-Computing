import numpy as np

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
                if np.prod(new_shape) != arr.size:
                    print("The new shape is not compatible with the original array size.\n")
                    return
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
    return np.mean(arr), np.median(arr), np.std(arr), np.var(arr), np.min(arr), np.max(arr)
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
            if arr.ndim != 2 or arr.shape[0] != arr.shape[1]:
                print("Eigenvalues and Eigenvectors can only be calculated for square matrices.\n")
                return
            result = np.linalg.eig(arr)
            return result
        elif user == 4:
            try:
                if arr.ndim != 2 or arr.shape[0] != arr.shape[1]:
                    print("Inverse can only be calculated for square matrices.\n")
                    return
                result = np.linalg.inv(arr)
                return result
            except np.linalg.LinAlgError:
                print("The determinant is zero therefore no inverse possible\n")
        elif user == 5:
            result = np.linalg.matrix_rank(arr)
            return result
        elif user == 6:
            return
    except ValueError:
        print("Please enter a valid option\n")

def numerical_computations(arr,arr2):
    try:
        user = int(input("1. Gradient\n2. Histogram\n3. Correlation\n4. Covariance\n5. Euclidean Distance\n6. Exit\nPlease enter your choice: "))
        if user == 1:
            if arr.size < 2:
                print("Gradient requires at least two data points.\n")
                return
            result = np.gradient(arr)
            return result
        elif user == 2:
            counts,edges = np.histogram(arr, bins='auto')
            print(f"Counts: {counts}\n")
            print(f"Edges: {edges}\n")
            return
        elif user == 3:
            if arr.shape != arr2.shape:
                print("Correlation requires both arrays to have the same shape.\n")
                return
            result = np.corrcoef(arr, arr2)
            return result
        elif user == 4:
            if arr.shape != arr2.shape:
                print("Covariance requires both arrays to have the same shape.\n")
                return
            result = np.cov(arr, arr2)
            return result
        elif user == 5:
            if arr.shape != arr2.shape:
                print("Euclidean distance requires both arrays to have the same shape.\n")
                return
            result = np.linalg.norm(arr - arr2)
            return result
    except ValueError:
        print("Please enter a valid option\n")

def mathematical_calculations(arr):
    print("Mathematical Calculations\n")
    try:
        user = int(input("1. Trigonometric\n2. Square\n3. Cube\n4. Exponential\n5. Logarithm\n6. Exit\nPlease enter your choice: "))
        if user == 1:
            print("Trigonometric Functions\n")
            try:
                trig_choice = int(input("1. Sine\n2. Cosine\n3. Tangent\n4. Exit\nPlease enter your choice: "))
                if trig_choice == 1:
                    return np.sin(arr)
                elif trig_choice == 2:
                    return np.cos(arr)
                elif trig_choice == 3:
                    return np.tan(arr)
                elif trig_choice == 4:
                    return
                else:
                    print("Please enter a valid option\n")
            except ValueError:
                print("Please enter a valid option\n")
        elif user == 2:
            return np.square(arr)
        elif user == 3:
            return np.power(arr, 3)
        elif user == 4:
            return np.exp(arr)
        elif user == 5:
            if np.any(arr <= 0):
                print("Logarithm is not defined for non-positive values.\n")
                return
            return np.log(arr)
        elif user == 6:
            return
        else:
            print("Please enter a valid option\n")
    except ValueError:
        print("Please enter a valid option\n")

def population_growth(initial,rate,years,step):
    if step <= 0:
        print("Step must be a positive number.\n")
        return
    if years <= 0:
        print("Years must be a positive number.\n")
        return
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
    return final, max_pop, min_pop, final_year-1

def multidim_array_operations(arr):
    print("Multidimensional Array Operations\n")
    try:
        user = int(input("1. Axis-wise Sum\n2. Axis Wise mean\n3. Row operations\n4. Column Operation\n5. Expanding Dimensions\n6. Exit\nPlease enter your choice: "))
        if user == 1:
            try:
                axis = int(input("Enter the axis (0 for rows, 1 for columns): "))
                return np.sum(arr, axis=axis)
            except ValueError:
                print("Invalid axis provided.\n")
            except IndexError:
                print("Axis index out of bounds.\n")
        elif user == 2:
            try:
                axis = int(input("Enter the axis (0 for rows, 1 for columns): "))
                return np.mean(arr, axis=axis)
            except ValueError:
                print("Invalid axis provided.\n")
        elif user == 3:
            try:
                row_index = int(input("Enter the row index: "))
                return arr[row_index]
            except IndexError:
                print("Row index out of bounds.\n")
        elif user == 4:
            try:
                col_index = int(input("Enter the column index: "))
                return arr[:, col_index]
            except IndexError:
                print("Column index out of bounds.\n")
        elif user == 5:
            try:
                axis = int(input("Enter the axis to expand (0 for rows, 1 for columns): "))
                return np.expand_dims(arr, axis=axis)
            except ValueError:
                print("Invalid axis provided.\n")
            except IndexError:
                print("Axis index out of bounds.\n")
        elif user == 6:
            return
        else:
            print("Please enter a valid option\n")
    except ValueError:
        print("Please enter a valid option\n")

if __name__ == "__main__":
    print("This module is intended to be imported and used in another script, not run directly.")