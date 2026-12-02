import ipaddress

def inspect_address(value):
    try:
        address = ipaddress.ip_address(value)
    except ValueError:
        return "Invalid IP address."
    category = ("Private" if address.is_private else
                "Loopback" if address.is_loopback else
                "Multicast" if address.is_multicast else
                "Reserved" if address.is_reserved else
                "Global/public" if address.is_global else "Special-use")
    return f"Valid IPv{address.version} address | Category: {category}"

if __name__ == "__main__":
    print("IP Address Checker")
    print(inspect_address(input("Enter an IPv4 or IPv6 address: ").strip()))
