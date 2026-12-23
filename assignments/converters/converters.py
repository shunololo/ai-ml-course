# Code example 12.3a: custom module
# The functions and constant below can be imported into another script
# with: import converters


def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32


def km_to_miles(km):
    return km * 0.621371


def kg_to_pounds(kg):
    return kg * 2.20462


EARTH_RADIUS_KM = 6371


# This part only runs when the file is run directly, not when it is imported
if __name__ == "__main__":
    print(celsius_to_fahrenheit(100))       # 212.0
    print(km_to_miles(10))                  # 6.21371
    print(round(kg_to_pounds(70), 2))       # 154.32
    print(EARTH_RADIUS_KM)                  # 6371
