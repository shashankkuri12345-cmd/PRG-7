import sys

def inr_to_usd(inr):
    return inr / 98

def usd_to_inr(usd):
    return usd * 98


if __name__ == "__main__":
    choice = sys.argv[1]
    amount = float(sys.argv[2])

    if choice == "INR":
        print("Indian Rupees:", amount)
        print("US Dollars:", inr_to_usd(amount))

    else:
        print("US Dollars:", amount)
        print("Indian Rupees:", usd_to_inr(amount))