isPrime = 10;

if(isPrime < 2):
    print("Not Prime")
else:
    for i in range(2, isPrime):
        if(isPrime % i == 0):
            print("Not Prime")
            break;
    else:
        print("Prime");