import art

print(art.logo)

bids = {}

while True:
    name = input("What is your name? ")
    bids[name] = int(input("What is your bid? "))
    print(bids)
    print("Are there any other bidders? Type 'yes or 'no'.")
    choice = input("Type 'yes' or 'no'?")
    if choice == 'no':
       break
    elif choice == 'yes':
        print("\n" * 320)
    else:
        print("The choice isn't recognized.")
        break

Higher = 0

for key in bids:
    Latest_bid = bids[key]
    if Latest_bid > Higher:
        Higher = Latest_bid
        winner = key
print(f"The winner is  {winner}  with a bid of ${Higher}")
