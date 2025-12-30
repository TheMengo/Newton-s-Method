def sqrt_newton(x):
    #the error we need to check
    error = 1e-7
    if x < 0:
        #cannot root a negative
        print(f"cannot square root a negative")
        return
    if x == 0:
        return 0
    else:
        if x > 1:
            guess = x / 2.0
        else:
            guess = x
    while True:
        #newtons for roots
        new = (guess + x/guess) * .5
        #check if it reaches the decimal requirement
        if abs(new - guess)/ guess < error:
            break
        #loops
        guess = new
    return new

def inverse(y):
    error = 1e-7
    #if it is already smmall enough just return y/2
    if abs(y) < 1e-10:
        return y/2
    
    x = y/2
    while True:
        # f(x) = 2x +x^2
        fx = 2 *x + x**2 - (1+ y)
        # f'(x) = 2 + 2x
        dfx = 2 + 2 * x
        
        #x1 = x- (f(x) -y) / f'(x)
        new_x = x - (fx)/ dfx
        
        #checks for error requirement
        if abs(new_x - x) / abs(new_x) < error:
            break
        #loops
        x = new_x
    return new_x


if __name__ == "__main__":
    # test cases
    test = input("Type 'test' for test: ")
    if test == 'test':
        print(f"Test Newton 1: square root of {4}: {sqrt_newton(4)}")
        print(f"Test Newton 2: square root of {.005}: {sqrt_newton(.005)}")
        print(f"Test Newton 3: square root of {593853495843}: {sqrt_newton(593853495843)}")
        print(f"Test Newton 4: square root of {0}: {sqrt_newton(0)}")
        print(f"Test Newton 5: square root of {4}: {sqrt_newton(4)}")
        print(f"Test Newton 6 (error): square root of {-1}: {sqrt_newton(-1)}")
        print(f"Test Inverse 1 : square root of {.9}: {inverse(.9)}")
        print(f"Test Inverse 2 : square root of {1.00000000000000001}: {inverse(1.00000000000000001)}")
        print(f"Test Inverse 3 : square root of {1.1}: {inverse(1.1)}")
        print(f"Test Inverse 4 : square root of {.90005}: {inverse(.90005)}")
        print(f"Test Inverse 5 : square root of {1e-06}: {inverse(1e-06)}")
        print(f"Test Inverse 6 (error) : square root of {-1}: {inverse(-1)}")
        print(f"Test Compare 1: square root of {1}, Newtons: {sqrt_newton(1)}, Inverse: {inverse(1)}")
        print(f"Test Compare 2: square root of {.5}, Newtons: {sqrt_newton(.5)}, Inverse: {inverse(.5)}")
        print(f"Test Compare 3: square root of {1.0001}, Newtons: {sqrt_newton(1.0001)}, Inverse: {inverse(1.0001)}")
        print(f"Test Compare 4: square root of {.9999}, Newtons: {sqrt_newton(.9999)}, Inverse: {inverse(.9999)}")
        print(f"Test Compare 5: square root of {2}, Newtons: {sqrt_newton(2)}, Inverse: {inverse(2)}")
    else:
        #standard inputs
        method = input("Input 1 for large values and 2 for small: ")
        num = float(input("Enter a number: "))
        if method == '1':
            print(f"Square root of {num}: {sqrt_newton(num)}")
        elif method == '2':
            print(f"Square root of {num}: {inverse(num)}")
        else:
            print(f"not a valid method")
