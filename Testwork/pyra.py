ast:int = round(float(input("Enter number for pyramid layer: ")))

def pyramid(star: int) -> None:
    space:int = star
    sta:int = 1

    for i in range(star):
        for j in range(space):
            print(" ", end='')
        space -= 1
        for x in range(sta):
            print("*", end='')
        print(end=None)
        sta += 2
    print(end=None)
pyramid(ast)

print(f"\nNo. of asterisk @ the bottom: {(ast * 2) - 1}\nNo. of total asterisks: {ast * ast}\n")

def revpyramid(star: int) -> None:
    spa:int = 1
    sta:int = (star * 2) - 1

    for _ in range(star):
        for a in range(spa):
            print(" ", end='')
        spa += 1
        for x in range(sta):
            print("*", end='')
        print(end=None)
        sta -= 2
    print(end=None)
revpyramid(ast)

def rightPyramid(star: int) -> None:
    sta = 1

    for _ in range(star):
        for a in range(sta):
            print("*", end='')
        sta += 2  
        print(end=None)  
    print(end=None)   
rightPyramid(ast)

def oppRightPyramid(star: int) -> None:
    sta = (star * 2) - 1

    for _ in range(star):
        for a in range(sta):
            print("*", end='')
        sta -= 2  
        print(end=None)
    print(end=None)    
oppRightPyramid(ast)

def leftPyramid(star: int) -> None:
    spa = (star * 2) - 1
    sta = 1


    for _ in range(star):
        for a in range(spa):
            print(" ", end='')
        spa -= 2  
        for b in range(sta):
            print("*", end='')
        sta += 2
        print(end=None)  
    print(end=None)   
leftPyramid(ast)

def oppLeftPyramid(star: int) -> None:
    spa = 1
    sta = (star * 2) - 1


    for _ in range(star):
        for a in range(spa):
            print(" ", end='')
        spa += 2  
        for b in range(sta):
            print("*", end='')
        sta -= 2
        print(end=None)
    print(end=None)
oppLeftPyramid(ast)

# ------------------------------------------------------------------------------------------------------------
#  Scanty

def scantyPyramid(star: int) -> None:
    spa = star
    pace = 1

    for i in range(star):
        for a in range(spa):
            print(" ", end='')
        spa -= 1

        if i == 0:
            print("*")

        if i > 0 and i < star - 1:
            print("*", end='')
            for b in range(pace):
                print(" ", end='')
            print("*")
            pace += 2

        if i == star - 1:
            print("*", end='')
            for b in range(star - 1):
                print(" *", end='')
    print(end=None)
scantyPyramid(ast)

def oppScantyPyramid(star: int) -> None:
    spa = 1
    pace = (star - 2) * 2 - 1
    # pace = (star - 2) - 5

    for i in range(star):
        for a in range(spa):
            print(" ", end='')
        spa += 1

        if i == 0:
            print("*", end='')
            for b in range(star - 1):
                print(" *", end='')
            print(end=None)

        if i > 0 and i < star - 1:
            print("*", end='')
            for b in range(pace):
                print(" ", end='')
            print("*")
            pace -= 2

        if i == star - 1:
            print("*")
    print(end=None)
oppScantyPyramid(ast)

def scantyRight(star: int) -> None:
    spa = star
    pace = 1

    for i in range(star):
        if i == 0:
            print("*")

        if i > 0 and i < star - 1:
            print("*", end='')
            for b in range(pace):
                print(" ", end='')
            print("*")
            pace += 2

        if i == star - 1:
            print("*", end='')
            for b in range(star - 1):
                print(" *", end='')
    print(end=None)
scantyRight(ast)

def oppScantyRight(star: int) -> None:
    spa = star
    # pace = ((star - 2) * 2) - 1
    pace = (star * 2) - 5

    for i in range(star):
        if i == 0:
            print("*", end='')
            for b in range(star - 1):
                print(" *", end='')
            print(end=None)

        if i > 0 and i < star - 1:
            print("*", end='')
            for b in range(pace):
                print(" ", end='')
            print("*")
            pace -= 2

        if i == star - 1:
            print("*")
            
    print(end=None)
oppScantyRight(ast)



def scantyLeft(star: int) -> None:
    spa = (star * 2) - 1
    pace = 1

    for i in range(star):
        for _ in range(spa):
            print(" ", end='')
        spa -= 2

        if i == 0:
            print("*")

        if i > 0 and i < star - 1:
            print("*", end='')
            for b in range(pace):
                print(" ", end='')
            print("*")
            pace += 2

        if i == star - 1:
            print("*", end='')
            for b in range(star - 1):
                print(" *", end='')
    print(end=None)
scantyLeft(ast)

def oppScantyLeft(star: int) -> None:
    spa = 1
    pace = (star * 2) - 5

    for i in range(star):
        for _ in range(spa):
            print(" ", end='')
        spa += 2

        if i == 0:
            print("*", end='')
            for b in range(star - 1):
                print(" *", end='')
            print(end=None)

        if i > 0 and i < star - 1:
            print("*", end='')
            for b in range(pace):
                print(" ", end='')
            print("*")
            pace -= 2

        if i == star - 1:
            print("*")
    print(end=None)
oppScantyLeft(ast)