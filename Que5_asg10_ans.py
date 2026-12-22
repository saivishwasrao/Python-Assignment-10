
def odd(no):

    result = []

    for i in range(1 , no + 1):
        if i % 2 != 0:
            print(i)
            result.append(i)

    return result
        

def main():

    num = int(input("Enter the value :"))

    ans = odd(num)

    print(ans)
    

    


if __name__ == "__main__":
    main()