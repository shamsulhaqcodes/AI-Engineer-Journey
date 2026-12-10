def main():
    try:
        a = int(input("Hey, Enter a number: "))
        print(a)
        return

        
    except Exception as e:
        print(e) 
        return


    finally:        # Even if the function run/return the value it runs 
        print("Hey I am inside of finally")


main()