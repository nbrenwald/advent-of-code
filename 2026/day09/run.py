
from pathlib import Path
from collections import deque

above = (-1,0)
below = (1,0)
left = (0,-1)
right = (0,1)
choices = ['-', '|', 'F', 'J', 'L', '7']

options = {
    "|" : {above:["|", "F", "7", "."],below:["|", "J", "L", "."],left:["|", "7", "J", "#", "."], right:["|", "F", "L", "#", "."]},
    "-" : {above:["-", "J", "L", "#", "."],below:["-", "F", "7", "#", "."],left:["-", "L", "F", "."], right:["-", "7", "J", "."]},
    "F" : {above:["-", "J", "L", "#", "."],below:["|", "L", "J", "."],left:["|", "7", "J", "#", "."], right:["-", "7", "J", "."]},
    "L" : {above:["|", "7", "F", "."],below:["-", "7", "F", "#", "."],left:["|", "7", "J", "#", "."], right:["-", "7", "J", "."]},
    "7" : {above:["-", "L", "J", "#", "."],below:["|", "L", "J", "."],left:["-", "F", "L", "."], right:["|", "F", "L", "#", "."]},
    "J" : {above:["|", "7", "F", "."],below:["-", "7", "F", "#", "."],left:["-", "F", "L", "."], right:["|", "L", "F", "#", "."]},
}

def is_possible2(i, j, array, c):
    moves = options[c]

    c_above = array[i-1][j] if i >0 else '#'
    c_below = array[i+1][j] if i <len(array[i])-1 else '#'
    c_left = array[i][j-1] if j>0 else '#'
    c_right = array[i][j+1] if j <len(array[i])-1 else '#'
    #print(f"checking if c={c} is possible at i={i},j={j} above={c_above}, below={c_below}, left={c_left}, right={c_right}")
    #print(c_above in options[c][above] and c_below in options[c][below] and c_left in options[c][left] and c_right in options[c][right])
    return c_above in options[c][above] and c_below in options[c][below] and c_left in options[c][left] and c_right in options[c][right]


def check_element(array, i, j):
    #abandoned, too complex
    for i in range(len(array)):
        for j in range(len(array[i])):
            if(array[i][j] == '.'):
                #if the above and below is equal to '|' it must be '|'
                if i>0 and i <len(array)-1 and array[i-1][j] == '|' and array[i+1][j] == '|':
                    array[i][j] = '|'
                #if the left and right are '-' then must be '-'
                elif j>0 and j <len(array[i])-1 and array[i][j-1] == '-' and array[i][j+1] == '-':
                    array[i][j] = '-'
                elif (i==0 or array[i-1][j]=='#' or array[i-1][j]=='L' or array[i-1][j]=='J' ) and (j==0 or array[i][j-1]=='#'):
                    array[i][j] = 'F'
                elif (i==0 or array[i-1][j]=='#' or array[i-1][j]=='L' or array[i-1][j]=='J' ) and (j==len(array[i])-1 or array[i][j+1]=='#'):
                    array[i][j] = '7'
                elif (i==len(array)-1 or array[i+1][j]=='#' or array[i+1][j]=='F' or array[i+1][j]=='7' ) and (j==0 or array[i][j-1]=='#'):
                    array[i][j] = 'L'
                elif (i==len(array)-1 or array[i+1][j]=='#' or array[i+1][j]=='F' or array[i+1][j]=='7' ) and (j==len(array[i])-1 or array[i][j+1]=='#' or array[i][j+1]=='F' or array[i][j+1]=='L'):
                    array[i][j] = 'J'
                elif(j>0 and j<len(array[i])-1 and (array[i][j-1]=='F' or array[i][j-1]=='L') and (array[i][j+1]=='7' or array[i][j+1]=='J')):
                    array[i][j] = '-'
                elif i>0 and i <len(array)-1 and (array[i-1][j] == '|' or array[i-1][j] == '7' or array[i-1][j] == 'F') and array[i+1][j] == '|':
                    array[i][j] = '|'


def score(array):
    scores = {'|' : 2,
    '-' : 3,
    'F' : 5,
    '7' : 7,
    'L' : 11,
    'J' : 13}

    score = 0
    for i in range(len(array)):
        for j in range(len(array[i])):
            if array[i][j] in scores :
                score += (1+ i + (1000*j)) * scores[array[i][j]]

    return score


def print_array(arr):
    for row in arr:
        for element in row:
            print(element, end="")
        print("")
    print("")



def is_possible(i, j, array, c):
    if array[i][j] == '#':
        return False
    if c == 'F':
        if (i >0 and array[i-1][j] == "|"):
            return False
        elif (i == len(array)-1):
            return False
        elif (j == len(array[i])-1):
            return False
        elif (i < len(array)-1 and (array[i+1][j] == "|" or array[i+1][j] == "F" or array[i+1][j] == "J") ):
            return False
        elif (j < len(array[i])-1 and (array[i][j+1] == "|" or array[i][j+1] == "#" or array[i][j+1] == "L" or array[i][j+1] == "F")):
            return False
        elif (j > 0 and array[i][j-1] == "F" or array[i][j-1] == "L" or array[i][j-1] == "-"):
            return False
        return True
    if c == 'L':
        if (i <len(array)-1 and array[i+1][j] == "|"):
            return False
        if (i == 0):
            return False
        if (j == len(array[i])-1 or (array[i][j+1] == "|" or array[i][j+1] == "#" or array[i][j+1] == "L" or array[i][j+1] == "F")):
            return False
        if (j >0 and (array[i][j-1] == 'L' or array[i][j-1] == 'F' or array[i][j-1] == '-' )):
            return False
        if (i >0 and (array[i-1][j] == 'L' or array[i-1][j] == 'J' or array[i-1][j] == '-' )):
            return False
        return True
    elif c == '7':
        if (i >0 and array[i-1][j] == "|"):
            return False
        elif (j == 0):
            return False
        elif (j >0 and (array[i][j-1] == "|" or array[i][j-1] == "#" or array[i][j-1] == "J" or array[i][j-1] == "7")):
            return False
        elif (j < len(array[i])-1 and (array[i][j+1] == "7" or array[i][j+1] == "J" or array[i][j+1] == "-")):
            return False
        elif (i < len(array[i])-1 and (array[i+1][j] == "7" or array[i+1][j] == "F" or array[i+1][j] == "-")):
            return False
        return True
    elif c == 'J':
        if (i < len(array)-1 and array[i+1][j] == "|"):
            return False
        if (i == 0):
            return False
        if (j == 0 or (array[i][j-1] == "|" or array[i][j-1] == "#" or array[i][j-1] == "J" or array[i][j-1] == "7")):
            return False
        if (j < len(array[i])-1 and (array[i][j+1] == "J" or array[i][j+1] == "7" )):
            return False
        return True
    elif c == '|':
        if i == 0:
            return False
        elif i == len(array)-1:
            return False
        elif array[i-1][j] == '#' or array[i-1][j] == 'L' or array[i-1][j] == 'J':
            return False
        elif array[i+1][j] == '#' or array[i+1][j] == '7' or array[i+1][j] == 'F':
            return False
        return True
    elif c == '-':
        if j == 0:
            return False
        elif j == len(array[i])-1:
            return False
        elif array[i][j-1] == '#' or array[i][j-1] == '7' or array[i][j-1] == 'J':
            return False
        elif array[i][j+1] == '#' or array[i][j+1] == 'L' or array[i][j+1] == 'F':
            return False
        return True
    return False

def solve0(text):
    array = []
    choices = ['-', '|', 'F', 'J', 'L', '7']
    for line in text.splitlines():
        array.append(list(line))
    print_array(array)

    old_score = 0
    new_score = score(array)

    while old_score != new_score:
        print_array(array)
        old_score = new_score
        for i in range(len(array)):
            for j in range(len(array[i])):
                #check every element.
                if array[i][j] == '.':
                    possible_traces = set()
                    for c in choices:
                        if is_possible(i, j, array, c):
                            possible_traces.add(c)

                    if len(possible_traces) == 1:
                        array[i][j] = possible_traces.pop()
                        print_array(array)
                    if i==0 and j==9:
                        print(f"possible_traces={possible_traces}")
        new_score = score(array)
        print_array(array)
        print(f"old_score: {old_score}, new_score: {new_score}")
    return new_score

def contains_loop_at(array, i, j):
    length = 0
    queue = deque()
    visited = set()
    if array[i][j] != '.' and array[i][j] != '#':
        queue.append(((i, j), (-1,-1)))
        while queue:
            length += 1
            #print(length)
            (i,j), (parent_i, parent_j) =queue[0]
            queue.popleft()
            visited.add((i, j))
            if array[i][j] == 'F':
                neighbour_i, neighbour_j = i, j+1
                if array[neighbour_i][neighbour_j] != '.':
                    if (neighbour_i,neighbour_j) not in visited:
                        queue.append(((neighbour_i, neighbour_j),(i,j)))
                    elif (neighbour_i, neighbour_j) != (parent_i, parent_j):
                        return (length,visited)
                neighbour_i, neighbour_j = i+1, j
                if array[neighbour_i][neighbour_j] != '.':
                    if (neighbour_i,neighbour_j) not in visited:
                        queue.append(((neighbour_i, neighbour_j),(i,j)))
                    elif (neighbour_i, neighbour_j) != (parent_i, parent_j):
                        return (length,visited)
            if array[i][j] == 'J':
                neighbour_i, neighbour_j = i-1, j
                if array[neighbour_i][neighbour_j] != '.':
                    if (neighbour_i,neighbour_j) not in visited:
                        queue.append(((neighbour_i, neighbour_j),(i,j)))
                    elif (neighbour_i, neighbour_j) != (parent_i, parent_j):
                        return (length,visited)
                neighbour_i, neighbour_j = i, j-1
                if array[neighbour_i][neighbour_j] != '.':
                    if (neighbour_i,neighbour_j) not in visited:
                        queue.append(((neighbour_i, neighbour_j),(i,j)))
                    elif (neighbour_i, neighbour_j) != (parent_i, parent_j):
                        return (length,visited)
            if array[i][j] == 'L':
                neighbour_i, neighbour_j = i-1, j
                if array[neighbour_i][neighbour_j] != '.':
                    if (neighbour_i,neighbour_j) not in visited:
                        queue.append(((neighbour_i, neighbour_j),(i,j)))
                    elif (neighbour_i, neighbour_j) != (parent_i, parent_j):
                        return (length,visited)
                neighbour_i, neighbour_j = i, j+1
                if array[neighbour_i][neighbour_j] != '.':
                    if (neighbour_i,neighbour_j) not in visited:
                        queue.append(((neighbour_i, neighbour_j),(i,j)))
                    elif (neighbour_i, neighbour_j) != (parent_i, parent_j):
                        return (length,visited)
            if array[i][j] == '7':
                neighbour_i, neighbour_j = i, j-1
                if array[neighbour_i][neighbour_j] != '.':
                    if (neighbour_i,neighbour_j) not in visited:
                        queue.append(((neighbour_i, neighbour_j),(i,j)))
                    elif (neighbour_i, neighbour_j) != (parent_i, parent_j):
                        return (length,visited)
                neighbour_i, neighbour_j = i+1, j
                if array[neighbour_i][neighbour_j] != '.':
                    if (neighbour_i,neighbour_j) not in visited:
                        queue.append(((neighbour_i, neighbour_j),(i,j)))
                    elif (neighbour_i, neighbour_j) != (parent_i, parent_j):
                        return (length,visited)
            if array[i][j] == '-':
                neighbour_i, neighbour_j = i, j+1
                if array[neighbour_i][neighbour_j] != '.':
                    if (neighbour_i,neighbour_j) not in visited:
                        queue.append(((neighbour_i, neighbour_j),(i,j)))
                    elif (neighbour_i, neighbour_j) != (parent_i, parent_j):
                        return (length,visited)
                neighbour_i, neighbour_j = i, j-1
                if array[neighbour_i][neighbour_j] != '.':
                    if (neighbour_i,neighbour_j) not in visited:
                        queue.append(((neighbour_i, neighbour_j),(i,j)))
                    elif (neighbour_i, neighbour_j) != (parent_i, parent_j):
                        return (length,visited)
            if array[i][j] == '|':
                neighbour_i, neighbour_j = i-1, j
                if array[neighbour_i][neighbour_j] != '.':
                    if (neighbour_i,neighbour_j) not in visited:
                        queue.append(((neighbour_i, neighbour_j),(i,j)))
                    elif (neighbour_i, neighbour_j) != (parent_i, parent_j):
                        return (length,visited)
                neighbour_i, neighbour_j = i+1, j
                if array[neighbour_i][neighbour_j] != '.':
                    if (neighbour_i,neighbour_j) not in visited:
                        queue.append(((neighbour_i, neighbour_j),(i,j)))
                    elif (neighbour_i, neighbour_j) != (parent_i, parent_j):
                        return (length,visited)
    return (0,visited)


def max_loop_length(array):
    loop_length = 0
    v = set()
    for i in range(len(array)):
        for j in range(len(array[i])):
            if (i,j) not in v:
                (length,visited) = contains_loop_at(array, i, j)
                for element in visited:
                    v.add(element)
                loop_length = max(loop_length, length)
                if loop_length >0 :
                    return loop_length
    return loop_length

def prefill(array,target):
    old_score = 0
    new_score = score(array)

    while old_score != new_score:
        #print_array(array)
        old_score = new_score
        for i in range(len(array)):
            for j in range(len(array[i])):
                # check every element.
                if array[i][j] == '.':
                    possible_traces = set()
                    for c in choices:
                        if is_possible2(i, j, array, c):
                            if target:
                                array[i][j] = c
                                loop_length = contains_loop_at(array, i, j)[0]
                                if loop_length == 0 or loop_length == target+1:
                                    possible_traces.add(c)
                                array[i][j] = '.'
                            else:
                                possible_traces.add(c)
                    if len(possible_traces) == 1:
                        array[i][j] = possible_traces.pop()
                    elif len(possible_traces) == 0:
                        print(f"possible_traces={possible_traces} i={i}, j={j}")
                        return False
        new_score = score(array)
        # print(f"old_score: {old_score}, new_score: {new_score}")
    return True


def solve(text):
    array = []

    for line in text.splitlines():
        array.append(list(line))
    print_array(array)
    prefill(array, None)
    print_array(array)
    return score(array)




def get_choices(array, i, j):
    possible_traces = set()
    if array[i][j] == '#':
        return possible_traces
    if array[i][j] != '.':
        possible_traces.add(array[i][j])
        return possible_traces
    for c in choices:
        if is_possible2(i, j, array, c):
            possible_traces.add(c)
    return possible_traces

def solve2(text):
    #call solve 1 to get some of them.
    array = []
    depth =0
    max_depth = 0

    for line in text.splitlines():
        array.append(list(line))

    #The solution
    visited = set()

    hashes =0
    for i in range(0,len(array)):
        for j in range(0,len(array[i])):
            if array[i][j] == '#':
                hashes += 1


    target = (len(array) * len(array[0])) - hashes -1
    print(f"target = {(len(array) * len(array[0])) - hashes -1}")

    prefill(array,None)
    stack = deque()
    stack.append((0, 0,array,'F', "PROCESS"))

    while len(stack) > 0:
        (i, j, old, new, mode) = stack.pop()
        max_depth = max(max_depth, depth)
        if mode == "CLEAN":
            depth -=1
            visited.remove((i, j))
            array = old
        else:
            depth+=1
            old = [row[:] for row in array]
            #add a copy of the array at this point, so we can revert to it.
            stack.append((i, j, old, new, "CLEAN"))
            visited.add((i,j))

            array[i][j] = new
            worth_exploring = prefill(array,None) if array[i][j]!= old[i][j] else True

            # get the choices and try one
            if worth_exploring:
                loop_length = max_loop_length(array) if array[i][j]!= old[i][j] else 0




                if loop_length == (len(array) * len(array[0])) - hashes:
                    print("COMPLETE !")
                    print(f"max_depth = {max_depth}")
                    #print_array(array)
                    s = score(array)
                    return s
                #no -loops
                if loop_length == 0:
                    min_choices = {}
                    for row_index in range(0, len(array)):
                        for col_index in range(0, len(array[row_index])):
                            if array[row_index][col_index] == '.':
                                min_choices[(row_index, col_index)] = get_choices(array, row_index, col_index)
                    next_i = -1
                    next_j = -1
                    choices = 10
                    print(len(min_choices))

                    next_i, next_j = min(
                        min_choices,
                        key=lambda position: len(min_choices[position]),
                    )


                    for c in min_choices[(next_i, next_j)]:
                            stack.append((next_i, next_j, array, c,"PROCESS"))



    return  score(array)


def solve2old(text):
    #call solve 1 to get some of them.
    array = []

    for line in text.splitlines():
        array.append(list(line))

    #The solution
    visited = set()

    hashes =0
    for i in range(0,len(array)):
        for j in range(0,len(array[i])):
            if array[i][j] == '#':
                hashes += 1

    print_array(array)
    target = (len(array) * len(array[0])) - hashes -1
    print(f"target = {(len(array) * len(array[0])) - hashes -1}")

    prefill(array,None)
    stack = deque()
    stack.append((0, 0,array,'F', "PROCESS"))

    while len(stack) > 0:
        (i, j, old, new, mode) = stack.pop()

        if mode == "CLEAN":
            visited.remove((i, j))
            array = old
        else:
            old = [row[:] for row in array]
            #add a copy of the array at this point, so we can revert to it.
            stack.append((i, j, old, new, "CLEAN"))
            visited.add((i,j))

            array[i][j] = new
            worth_exploring = prefill(array,None) if array[i][j]!= old[i][j] else True

            # get the choices and try one
            if worth_exploring:
                loop_length = max_loop_length(array) if array[i][j]!= old[i][j] else 0

                if loop_length == (len(array) * len(array[0])) - hashes:
                    print("COMPLETE !")
                    print_array(array)
                    s = score(array)
                    return s
                #no -loops
                if loop_length == 0:

                    if new == 'F':
                        if (i + 1, j) not in visited:
                            choices = get_choices(array, i+1,j)
                            if len(choices) > 0:
                                for c in choices:
                                    stack.append((i + 1, j, array, c,"PROCESS"))
                        elif (i, j + 1) not in visited:
                            choices = get_choices(array, i, j +1)
                            if len(choices) > 0:
                                for c in choices:
                                    stack.append((i, j+1, array, c,"PROCESS"))
                    elif new == '-':
                        if (i, j - 1) not in visited:
                            choices = get_choices(array, i, j-1)
                            if len(choices) > 0:
                                for c in choices:
                                    stack.append((i, j-1, array, c,"PROCESS"))
                        elif (i, j + 1) not in visited:
                            choices = get_choices(array, i, j + 1)
                            if len(choices) > 0:
                                for c in choices:
                                    stack.append((i, j + 1, array, c,"PROCESS"))
                    elif new == '7':
                        if (i + 1, j) not in visited:
                            choices = get_choices(array, i+1, j)
                            if len(choices) > 0:
                                for c in choices:
                                    stack.append((i+1, j, array, c,"PROCESS"))
                        elif (i, j - 1) not in visited:
                            choices = get_choices(array, i, j-1)
                            if len(choices) > 0:
                                for c in choices:
                                    stack.append((i, j-1, array, c,"PROCESS"))
                    elif new == 'J':
                        if (i - 1, j) not in visited:
                            choices = get_choices(array, i - 1, j)
                            if len(choices) > 0:
                                for c in choices:
                                    stack.append((i - 1, j, array, c,"PROCESS"))
                        elif (i, j - 1) not in visited:
                            choices = get_choices(array, i, j-1)
                            if len(choices) > 0:
                                for c in choices:
                                    stack.append((i, j-1, array, c,"PROCESS"))
                    elif new == 'L':
                        if (i - 1, j) not in visited:
                            choices = get_choices(array, i-1, j)
                            if len(choices) > 0:
                                for c in choices:
                                    stack.append((i-1, j, array, c,"PROCESS"))
                        elif (i, j + 1) not in visited:
                            choices = get_choices(array, i, j + 1)
                            if len(choices) > 0:
                                for c in choices:
                                    stack.append((i, j + 1, array, c,"PROCESS"))
                    elif new == '|':
                        if (i - 1, j) not in visited:
                            choices = get_choices(array, i-1, j)
                            if len(choices) > 0:
                                for c in choices:
                                    stack.append((i-1, j, array, c,"PROCESS"))
                        elif (i + 1, j) not in visited:
                            choices = get_choices(array, i+1, j)
                            if len(choices) > 0:
                                for c in choices:
                                    stack.append((i+1, j, array, c,"PROCESS"))

    return  score(array)


def solve3(text):
    #call solve 1 to get some of them.
    array = solve(text)
    print_array(array)

    #The solution
    visited = set()



    hashes =0
    for i in range(0,len(array)):
        for j in range(0,len(array[i])):
            if array[i][j] == '#':
                hashes += 1


    stack = deque()
    stack.append((0, 0,'F','F', "PROCESS"))

    #The stack holds the position, and what the character of the array was. we use that during backtracking to set it back to what it was.
    #(0,0,F)
    # mark (0,0) as visited
    # work out the next moves  (0,1,-) and (1,0,L)

    # stack now has (0,0,F), (1,0,L), (0,1,-)
    # 0,1 as visited,w ork out next moves (0,2,7)

    # stack is now (0,0,F), (1,0,L), (0,1,-), (0,2,7)
    # mark 0,2 as visited
    #work out next moves (1,2, |), (1,2,J) (1,2,L)

    # stack is now (0,0,F), (1,0,L), (0,1,-), (0,2,7), (1,2, |), (1,2,J) (1,2,L)
    # mark  (1,2) as visited,
    # work out next move . If no nxt move, mark 1,2 as unvisited. Set it back to what it was in the first map.
    max = 0
    while len(stack) > 0:
        if len(visited) > max:
            max = len(visited)
            print(f"len(visited)={len(visited)}, target={len(array)*len(array[0])-hashes}")
        (i, j, old, new, mode) = stack.pop()

        if mode == "CLEAN":
            visited.remove((i, j))
            array[i][j] = old
        else:

            visited.add((i,j))
            stack.append((i,j,old,new,"CLEAN"))
            array[i][j] = new
            #print(f"i: {i}, j: {j}, visited size: {len(visited)}")
            #print_array(array)

            if len(visited) == (len(array) * len(array[0])) - hashes - 1:
                print("COMPLETE !")
                print_array(array)
                s = score(array)
                return s


            # get the choices and try one
            if new == 'F':
                if (i + 1, j) not in visited:
                    choices = get_choices(array, i+1,j, visited)
                    if len(choices) > 0:
                        for c in choices:
                            stack.append((i + 1, j, array[i+1][j], c,"PROCESS"))
                elif (i, j + 1) not in visited:
                    choices = get_choices(array, i, j +1, visited)
                    if len(choices) > 0:
                        for c in choices:
                            stack.append((i, j+1, array[i][j+1], c,"PROCESS"))
            elif new == '-':
                if (i, j - 1) not in visited:
                    choices = get_choices(array, i, j-1, visited)
                    if len(choices) > 0:
                        for c in choices:
                            stack.append((i, j-1, array[i][j-1], c,"PROCESS"))
                elif (i, j + 1) not in visited:
                    choices = get_choices(array, i, j + 1, visited)
                    if len(choices) > 0:
                        for c in choices:
                            stack.append((i, j + 1, array[i][j + 1], c,"PROCESS"))
            elif new == '7':
                if (i + 1, j) not in visited:
                    choices = get_choices(array, i+1, j, visited)
                    if len(choices) > 0:
                        for c in choices:
                            stack.append((i+1, j, array[i+1][j], c,"PROCESS"))
                elif (i, j - 1) not in visited:
                    choices = get_choices(array, i, j-1, visited)
                    if len(choices) > 0:
                        for c in choices:
                            stack.append((i, j-1, array[i][j-1], c,"PROCESS"))
            elif new == 'J':
                if (i - 1, j) not in visited:
                    choices = get_choices(array, i - 1, j, visited)
                    if len(choices) > 0:
                        for c in choices:
                            stack.append((i - 1, j, array[i - 1][j], c,"PROCESS"))
                elif (i, j - 1) not in visited:
                    choices = get_choices(array, i, j-1, visited)
                    if len(choices) > 0:
                        for c in choices:
                            stack.append((i, j-1, array[i][j-1], c,"PROCESS"))
            elif new == 'L':
                if (i - 1, j) not in visited:
                    choices = get_choices(array, i-1, j, visited)
                    if len(choices) > 0:
                        for c in choices:
                            stack.append((i-1, j, array[i-1][j], c,"PROCESS"))
                elif (i, j + 1) not in visited:
                    choices = get_choices(array, i, j + 1, visited)
                    if len(choices) > 0:
                        for c in choices:
                            stack.append((i, j + 1, array[i][j + 1], c,"PROCESS"))
            elif new == '|':
                if (i - 1, j) not in visited:
                    choices = get_choices(array, i-1, j, visited)
                    if len(choices) > 0:
                        for c in choices:
                            stack.append((i-1, j, array[i-1][j], c,"PROCESS"))
                elif (i + 1, j) not in visited:
                    choices = get_choices(array, i+1, j, visited)
                    if len(choices) > 0:
                        for c in choices:
                            stack.append((i+1, j, array[i+1][j], c,"PROCESS"))

    return  score(array)




def backtracking(array, i,j, visited,hashes):
    #print(f"i: {i}, j: {j}, visited size: {len(visited)}")
    #print_array(array)

    if len(visited) == (len(array) * len(array[0]))-hashes-1:
        print("COMPLETE !")
        print_array(array)
        s = score(array)
        return s


    if array[i][j] == '.':
        possible_traces = set()
        for c in choices:
            if is_possible2(i, j, array, c):
                possible_traces.add(c)
        for trace in possible_traces:
            array[i][j] = trace
            backtracking(array, i, j, visited,hashes)
            array[i][j] = '.'

        #get the choices and try one
    elif array[i][j] == 'F':
        if (i+1,j) not in visited:
            visited.add((i+1,j))
            backtracking(array, i+1, j, visited,hashes)
            visited.remove((i+1,j))
        if (i, j+1) not in visited:
            visited.add((i, j+1))
            backtracking(array, i, j+1, visited,hashes)
            visited.remove((i, j + 1))
    elif array[i][j] == '-':
        if (i, j-1) not in visited:
            visited.add((i, j-1))
            backtracking(array, i, j-1, visited,hashes)
            visited.remove((i, j - 1))
        if (i, j+1) not in visited:
            visited.add((i, j+1))
            backtracking(array, i, j+1, visited,hashes)
            visited.remove((i, j + 1))
    elif array[i][j] == '7':
        if (i+1,j) not in visited:
            visited.add((i+1,j))
            backtracking(array, i+1, j, visited,hashes)
            visited.remove((i + 1, j))
        if (i, j-1) not in visited:
            visited.add((i, j-1))
            backtracking(array, i, j-1, visited,hashes)
            visited.remove((i, j - 1))
    elif array[i][j] == 'J':
        if (i-1,j) not in visited:
            visited.add((i-1,j))
            backtracking(array, i-1, j, visited,hashes)
            visited.remove((i - 1, j))
        if (i,j-1) not in visited:
            visited.add((i,j-1))
            backtracking(array, i, j-1, visited,hashes)
            visited.remove((i, j - 1))
    elif array[i][j] == 'L':
        if (i-1,j) not in visited:
            visited.add((i-1,j))
            backtracking(array, i-1, j, visited,hashes)
            visited.remove((i - 1, j))
        if (i,j+1) not in visited:
            visited.add((i,j+1))
            backtracking(array, i, j+1, visited,hashes)
            visited.remove((i, j + 1))
    elif array[i][j] == '|':
        if (i-1,j) not in visited:
            visited.add((i-1,j))
            backtracking(array, i-1, j, visited,hashes)
            visited.remove((i - 1, j))
        if (i+1,j) not in visited:
            visited.add((i+1,j))
            backtracking(array, i+1, j, visited,hashes)
            visited.remove((i + 1, j))

    #    Can go above or below
    #    is below in visited:
    #    else go left
    #if c = |:
    #    can go above or below

    #if we get back to (0,0) and size visited = grid size, then we found a solution





if __name__ == "__main__":
    folder = Path(__file__).parent
    sample = (folder / "sample.txt").read_text()
    test_data = (folder / "test.txt").read_text()

    expected_part1 = 1853455
    expected_part2 = 2663193

    sample_result = solve(sample)
    if expected_part1 is not None:
        assert sample_result == expected_part1, f"Expected {expected_part1}, got {sample_result}"
    print(f"Part 1 sample: {sample_result}")
    print(f"Part 1 answer: {solve(test_data)}")

    sample_result2 = solve2(sample)
    if expected_part2 is not None:
       assert sample_result2 == expected_part2, f"Expected {expected_part2}, got {sample_result2}"
    print(f"Part 2 sample: {sample_result2}")
    print(f"Part 2 answer: {solve2(test_data)}")
