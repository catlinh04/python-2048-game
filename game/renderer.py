def get_max_digit_num(arr):
    max_ele = 0
    for row in arr:
        for ele in row:
            if ele != 0 and (max_ele == 0 or ele > max_ele):
                max_ele = ele
    return len(str(max_ele)) if max_ele != 0 else 0

def display(x):
    max_space = get_max_digit_num(x)
    for row in x:
        cur_row = '|'
        print(cur_row , end='')
        for element in row:
            space_str = ' '
            if element != 0:
                numSpace = max_space - len(str(element))
                space_str *= numSpace
            else :
                space_str *= max_space
            print((space_str + str(element)) if element != 0 else space_str, end='|')
        print()