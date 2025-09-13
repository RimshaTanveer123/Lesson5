# Program to check if the temperature is suitable for wearing light clothes

# Ask the user to enter the current temperature
temperature = int(input("Enter the current temperature in °C: "))

# Define the temperature range for light clothes
if temperature >= 20 and temperature <= 30:
    print("The weather is suitable for wearing light clothes.")
elif temperature > 30:
    print("It's hot outside! Light clothes are suitable, but stay hydrated.")
else:
    print("It's too cold. Better wear a jacket or pullover.")
