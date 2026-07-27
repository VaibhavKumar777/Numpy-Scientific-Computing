import science
import numpy as np

loaded = np.array([])

def value_error():
    print("Please enter a valid numeric value\n")
while True:
    try:
        choose = int(input("1. Load your own dataset\n" \
        "2. Create a dataset\n" \
        "3. Create a random Dataset\n"))
        if choose == 1:
            text = input("Please enter filename with extension: ")
            loaded= science.load_data(text)
            print(f"The dataset {text} is loaded\n")
        elif choose == 2:
            try:
                shape = (input("Please Enter Vector(v) or Matrix(m): "))
                check = True
                if shape.lower() == 'm':
                        shapes = []
                        for _ in range(2):  # Assuming 2D matrix for simplicity
                            try:
                                shapes.append(int(input("Enter the shape one by one: ")))
                            except ValueError:
                                print("Enter integer only")
                                check = False
                                break
                        if check:
                            num = science.input_taker(tuple(shapes))
                elif shape.lower() == 'v':
                            try:
                                dim = int(input("Enter the dimension of the vector: "))
                                num = science.input_taker((dim,))
                            except ValueError:
                                    value_error()
            except ValueError:
                value_error()            
    except ValueError:
        value_error()