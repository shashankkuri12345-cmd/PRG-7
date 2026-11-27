import sys

def inr_to_usd(inr):
    return inr / 98

if __name__ == "__main__":
    inr = float(sys.argv[1])
    usd = inr_to_usd(inr)

    print("Indian Rupees:", inr)
    print("US Dollars:", usd)