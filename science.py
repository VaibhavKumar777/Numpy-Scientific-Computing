import numpy as np

data = np.array([])
def load_data(text):
    global data
    try:
        data = np.loadtxt(text,delimiter=",")
        return data
    except FileNotFoundError:
        print("This FILE doesn't exist\n")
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
        for i in range(shapes[0]):
            arr = list(map(int,input().split()))
            if len(arr) != shapes[1]:
                print("The shape of the matrix is not equal to the input shape\n")
                return input_taker(shapes)
            collect.append(arr)
        final = np.array(collect)
        return final
    raise ValueError("Shape must contain 1 or 2 dimensions.")
    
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
        arr[index] = [index,pop]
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


