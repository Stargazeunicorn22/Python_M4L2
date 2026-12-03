x = {'India': '0091', 'Australia': '0025', 'Nepal': '00977'}

y = input("Enter country name: ").strip().title()

try:
    print("Country code:", x[y])
except KeyError:
    print("Country code: Not Found")