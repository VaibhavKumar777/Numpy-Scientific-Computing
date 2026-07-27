import science
import numpy as np

loaded = np.array([])


def value_error():
    print("Please enter a valid numeric value\n")


while True:
    try:
        choose = int(
            input(
                "1. Load your own dataset\n"
                "2. Create a dataset\n"
                "3. Create a random Dataset\n"
            )
        )
        if choose == 1:
            text = input("Please enter filename with extension: ")
            loaded = science.load_data(text)
            print(f"The dataset {text} is loaded\n")
            break
        elif choose == 2:
            try:
                shape = input("Please Enter Vector(v) or Matrix(m): ")
                check = True
                if shape.lower() == "m":
                    shapes = []
                    for _ in range(2):  # Assuming 2D matrix for simplicity
                        try:
                            shapes.append(int(input("Enter the shape one by one: ")))
                        except ValueError:
                            print("Enter integer only")
                            check = False
                            break
                    if check:
                        loaded = science.input_taker(tuple(shapes))
                        break
                elif shape.lower() == "v":
                    try:
                        dim = int(input("Enter the dimension of the vector: "))
                        loaded = science.input_taker((dim,))
                    except ValueError:
                        value_error()
            except ValueError:
                value_error()
        elif choose == 3:
            try:
                shape = input("Please Enter Vector(v) or Matrix(m): ")
                if shape.lower() == "m":
                    shapes = []
                    for _ in range(2):  # Assuming 2D matrix for simplicity
                        try:
                            shapes.append(int(input("Enter the shape one by one: ")))
                        except ValueError:
                            print("Enter integer only")
                            break
                    loaded = np.random.randint(0, 100, size=tuple(shapes))
                    break
                elif shape.lower() == "v":
                    try:
                        dim = int(input("Enter the dimension of the vector: "))
                        loaded = np.random.randint(0, 100, size=(dim,))
                        break
                    except ValueError:
                        value_error()
            except ValueError:
                value_error()
        else:
            print("Please enter a valid option\n")
    except ValueError:
        value_error()
while True:
    print("=== Welcome to Scientific Compution ===\n")
    try:
        user = int(
            input(
                "1. Advanced Array Manipulation\n"
                "2. Statistical Analysis\n"
                "3. Linear Algebra Operations\n"
                "4. Numerical Computations\n"
                "5. Mathematical Calculations\n"
                "6. Multidimensional Array Operations\n"
                "7. Population Growth\n"
                "8. Exit\n"
                "Please enter your choice: "
            )
        )
        if user == 1:
            science.advance_array_manipulation(loaded)
        elif user == 2:
            science.statistical_analysis(loaded)
        elif user == 3:
            try:
                shape = input("Please Enter Vector(v) or Matrix(m): ")
                check = True
                if shape.lower() == "m":
                    shapes = []
                    for _ in range(2):  # Assuming 2D matrix for simplicity
                        try:
                            shapes.append(int(input("Enter the shape one by one: ")))
                        except ValueError:
                            print("Enter integer only")
                            check = False
                    if check:
                        loaded2 = science.input_taker(tuple(shapes))
                elif shape.lower() == "v":
                    try:
                        dim = int(input("Enter the dimension of the vector: "))
                        loaded2 = science.input_taker((dim,))
                    except ValueError:
                        value_error()
            except ValueError:
                value_error()
            result = science.linear_algebra_operations(loaded, loaded2)
            print(f"Result:\n{result}\n")
        elif user == 4:
            science.numerical_computations(loaded)
        elif user == 5:
            science.mathematical_calculations(loaded)
        elif user == 6:
            science.multidim_array_operations(loaded)
        elif user == 7:
            science.population_growth(initial=float(input("Enter the initial population: ")),
                rate=float(input("Enter the growth rate (in percentage): ")),
                years=float(input("Enter the number of years: ")),
                step=float(input("Enter the time step: ")))
        elif user == 8:
            break
        else:
            print("Please enter a valid option\n")
    except ValueError:
        value_error()
        continue
