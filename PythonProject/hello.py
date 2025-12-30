def print_asterisk_pattern(size):
    for i in range(size):
        for j in range(size):
            # Print asterisk if we're on the border (top row, bottom row, left col, right col)
            if(i==size/2):
                print('*', end='')
                print("\n")
            else:
                print(end=" ")



# Call the function with size 6 (as in the image)
print_asterisk_pattern(6)


