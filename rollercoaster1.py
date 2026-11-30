print("WELCOME TO THE ROLLER-COASTER!")
height = int(input("What is your height in cm? -> "))
bill = 0

if height >= 120:
    print("You can ride the rollercoaster!")
    
    age = int(input("What is your age? -> "))
    if age < 12:
        bill = 500
        print("Children's ticket are #500. ")

    elif age <= 18:
        bill = 1500
        print("Youth tickets are #1500. ")
    else:
        bill = 3000
        print("Adult tickets are #3000")

    wants_photo = input("Do you want a PHOTO taken? Y or N.-> ").strip().upper()
    while True:
        try:
            new_image = int(input("How many images were taken? ->"))
            if new_image < 0:
                print("Please enter 0 or more. ")
                continue
            break
        except ValueError:
            print("Please enter a whole number. ")

    if new_image < 5:
        price = 3000
    else:
        price = 7000

    print(f"Images: {new_image} | price: {price}")

    if wants_photo == "Y":
        bill += price
        #bill = bill + 3
        #"Add $3 to thier bill"

    print(f"Your final bill is {bill}")

else:
    print("sorry, you have to grow taller before you can RIDE. ")
