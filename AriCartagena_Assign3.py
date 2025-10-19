"""
Name: Ari Cartagena
Date: September 20, 2025
Assignment 3
"""


while True:
    print("How long it has been since the freezer lost power?")
    timeInput = input("Input hours and minutes separated by a space. (2 30): ")
    
    hoursString = ""
    minutesString = ""
    currentSpot = ""
    spaceFound = False
    for char in timeInput:
        if char == " " and not spaceFound:
            hoursString = currentSpot
            currentSpot = ""
            spaceFound = True
        else:
            currentSpot += char
    if spaceFound:
        minutesString = currentSpot
    else:
        print("Invalid input format")
        continue
    
    hours = int(hoursString)
    minutes = int(minutesString)

    t = hours + (minutes / 60.0)

    if t > 16:
        print("\n Freezer should be at room temperature now. Dispose all food.")
        t = 16

    tempC = (4 * t**2) / (t + 2) - 20
    tempF = (tempC * 9.0/5.0) + 32

    print(f"Elapsed time: {t:.1f} hours")
    print(f"Current freezer temp is: {tempC:.1f}°C")
    print(f"Current freezer temp is: {tempF:.1f}°F")

    if tempC >= -10.0:
        print("Ice cream has probably melted and is spoiled.")
    else:
        print("Your ice cream should still be okay.")

    if tempC > 4.5:
        print("Dispose all meat, poultry, and seafood. The temperature is too hot!")
    else:
        print("Your meat, poultry, and seafood should still be okay.")
        
    print("\n")

    powerStat = input("Is your power back on? (yes/no)")
    
    if powerStat == 'yes':
        print("\nThe power is back on!")
        break
    else:
        print("\nCheck status again\n")