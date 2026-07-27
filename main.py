
import science
import numpy as np

dataset = np.array([])


def value_error():
    print("Please enter a valid numeric value\n")

def data_creator():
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
                            dataset = science.input_taker(tuple(shapes))
                            return dataset
                    elif shape.lower() == "v":
                        try:
                            dim = int(input("Enter the dimension of the vector: "))
                            dataset = science.input_taker((dim,))
                            return dataset
                        except ValueError:
                            value_error()
    except ValueError:
                    value_error()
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
            dataset = science.load_data(text)
            if dataset is None:
                print("Failed to load dataset. Please check the filename and try again.\n")
                continue
            print(f"The dataset {text} is loaded\n")
            break
        elif choose == 2:
            dataset = data_creator()
            if dataset is None:
                print("Failed to create dataset. Please try again.\n")
                continue
            break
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
                    if any(dim <= 0 for dim in shapes):
                        print("Shape dimensions must be positive integers.\n")
                        continue
                    dataset = np.random.randint(0, 100, size=tuple(shapes))
                    break
                elif shape.lower() == "v":
                    try:
                        dim = int(input("Enter the dimension of the vector: "))
                        dataset = np.random.randint(0, 100, size=(dim,))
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
            result = science.advance_array_manipulation(dataset)
            if result is not None:
                print(f"Result:\n{result}\n")
        elif user == 2:
            if dataset.size == 0:
                print("Dataset is empty. Please load or create a dataset first.\n")
                continue 
            mean, median, std_dev, variance, minimum, maximum = science.statistical_analysis(dataset)
            if mean is not None:
                print(f"Mean: {mean}\n")
            if median is not None:
                print(f"Median: {median}\n")
            if std_dev is not None:
                print(f"Standard Deviation: {std_dev}\n")
            if variance is not None:
                print(f"Variance: {variance}\n")
            if minimum is not None:
                print(f"Minimum: {minimum}\n")
            if maximum is not None:
                print(f"Maximum: {maximum}\n")
        elif user == 3:
            dataset2 = data_creator()
            result = science.linear_algebra_operations(dataset, dataset2)
            if result is not None:
                print(f"Result:\n{result}\n")
        elif user == 4:
            dataset2 = data_creator()
            result = science.numerical_computations(dataset, dataset2)
            if result is not None:
                print(f"Result:\n{result}\n")
        elif user == 5:
            result = science.mathematical_calculations(dataset)
            if result is not None:
                print(f"Result:\n{result}\n")
        elif user == 6:
            result = science.multidim_array_operations(dataset)
            if result is not None:
                print(f"Result:\n{result}\n")
        elif user == 7:
            result = science.population_growth(initial=float(input("Enter the initial population: ")),
                rate=float(input("Enter the growth rate (in percentage): ")),
                years=float(input("Enter the number of years: ")),
                step=float(input("Enter the time step: ")))
            if result is not None:
                final, max_pop, min_pop, final_year = result
                print(f"Final Population: {final}\n")
                print(f"Maximum Population: {max_pop}\n")
                print(f"Minimum Population: {min_pop}\n")
                print(f"No. of Steps = {final_year}\n")
            
        elif user == 8:
            break
        else:
            print("Please enter a valid option\n")
    except ValueError:
        value_error()
        continue
