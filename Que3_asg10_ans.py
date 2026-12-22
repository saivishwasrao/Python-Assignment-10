def fact():
    a = int(input("Enter the value:"))

    result = 1

    for i in range(1 ,a + 1 ):
        result = result * i 

    print(result)



if __name__ == "__main__":
    fact()