print("=" * 45)
print("FOREIGN EXCHANGE CONVERTER")
print("=" * 45)

rates = {
    "KES": 1,
    "USD": 130,
    "GBP": 165,
    "EUR": 145,
}

print("\nAVAILABLE CURRENCIES")
print("KES - Kenyan Shilling")
print("USD - US Dollar")
print("GBP - British Pound")
print("EUR - Euro")
print("=" * 45)

amount = float(input("Enter amount: "))

from_currency = input("Convert from:")
to_currency = input("Convert to:").upper()

if amount <= 0:
    print("Invalid transaction amount.")

elif from_currency not in rates or to_currency not in rates:
     print("Invalid currency entered.")
else:
    amount_in_kes = amount * rates[from_currency]
    converted_amount = amount_in_kes / rates[to_currency]
    exchange_rate = rates[from_currency] / rates[to_currency]

    print()
    print("=" * 45)
    print("FOREIGN EXCHANGE TRANSATION REPORT")
    print("=" * 45)
    print("Transaction amount:", amount, from_currency)
    print("Base currency:", "KES")
    print("Target currency:", to_currency)
    print("Applied exchange rate:",round(exchange_rate, 6))
    print("Rate quotation:", 1,
     from_currency, "=", round(exchange_rate,6), to_currency)
    print("Converted amount:", round(converted_amount, 2), to_currency)
    print("=" * 45)