

balance = float(input("Hur mycket pengar har du på kontot: "))

if balance < 10 or balance > 10000:
    print("Detta konto är lite suspekt!")

elif balance >= 50 and balance <= 80:
    print("Det ser normalt ut.")