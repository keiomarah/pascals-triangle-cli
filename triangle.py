def validate_rows():

    """
    Validates input values for row are numerical and greater than 0.

    Parameters:
    None

    Returns:
    row_value (int): A validated number for the rows of Pascal's Triangle

    """
    while True:
        row_value = input("Enter number of rows: ")

        if row_value.isdigit():
            if (int(row_value) > 0):
                return int(row_value)
            else: 
                print("Error! Row must be greater 0")
        else:
            print("Error! Row must be a numerical value greater than 0.")

    return int(row_value)

    
def display_rows(triangle, height):

    """
    Displays the rows of Pascal's Triangle with centered formatting

    Args:
        triangle (List): A 2D list containing all the triangle values. 
        height (int): The height of the triangle in terms of the number of rows.

    Returns:
        None

    """
    max_number = max(triangle[-1])
    width = len(str(max_number))
    slot_width = int(width + 1)

    for i in range(len(triangle)):

        spaces = (height - i) * (slot_width // 2)
        print(" " * spaces, end="")

        for j in (triangle[i]):
            print(str(j).center(width), end=" ")
        print()

def initialise_rows(r):

    """
    Initialises a 2D list with all the values of the desired rows of Pascal's Triangle.

    Args:
        r (int): The number of desired rows

    Returns:
        None

    """
    previous_values = [1]
    pascal_values = []
    for i in range(1, r + 1):
        current_row = []
        for j in range(0, i):
            if (j == 0 or j == i - 1):
                current_row.append(1)
            else:
                x = previous_values[j - 1] + previous_values[j]
                current_row.append(x)
        pascal_values.append(current_row)
        previous_values = current_row

    display_rows(pascal_values, r)

def main():

    """
    Main function to execute the Pascal's Triangle visualiser
    """
    row = validate_rows()
    initialise_rows(row)

if __name__ == "__main__":
    main()
