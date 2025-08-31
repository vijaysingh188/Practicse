# n = 5
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print('*',end="")
#     print()

# for i in range(n,0,-1):
#     for j in range(1,i+1):
#         print("*",end="")
#     print()

# n = 4
# for i in range(1, n + 1):
#     print(' ' * (n - i) + '*' * (2 * i - 1))

# for i in range(n, 0, -1):
#     print(' ' * (n - i) + '*' * (2 * i - 1))
# # n = 4
# # for i in range(1, n + 1):
# #     print(' ' * (n - i) +  str(i) * (2 * i - 1))

# # n = 4
# # for i in range(1, n + 1):
# #     print(' ' * (n - i) + ' '.join(str(i) for _ in range(i)))

# n = 5
# for i in range(1, n + 1):
#     print(' ' * (n - i) + ' '.join(chr(64 + i) for _ in range(i)))


# # n = 4
# # for i in range(n - 1, 0,-1):
# #     print(' ' * (n - i) + '*' * (2 * i - 1))
# # for i in range(1, n + 1):
# #     print(' ' * (n - i) + '*' * (2 * i - 1))

# n = 5
# num =1
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(num,end=" ")
#         num = num+1
#     print()


# n = 5
# for i in range(n):
#     for j in range(n):
#         if i == 0 or i == n-1 or j == 0 or j == n-1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()


# n =4
# for i in range(1,n+1):
#     print("*"*i +" "*(2*(n-i))+"*"*i)
# for i in range(n,0,-1):
#     print("*"*i +" "*(2*(n-i))+"*"*i)




# n = 4
# for i in range(1, n + 1):
#     print(" "*(n-i)+str(i)*(2 * i - 1)+" "*(n-i))

# for i in range(n,0,-1):
#     print(" "*(n-i)+str(i)*(2 * i - 1)+" "*(n-i))


#######pascal triange
# n = 5
# for i in range(n):
#     print(" " * (n - i), end="")
#     coef = 1
#     for j in range(i + 1):
#         print(coef, end=" ")
#         coef = coef * (i - j) // (j + 1)
#     print()


import re

# Simple regex pattern for matching IPv4 addresses without word boundaries
ip_regex = r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}"

# List of potential IP addresses
ip_addresses = [
    "192.168.1.1", 
    "255.255.255.255", 
    "256.100.50.0", 
    "10.0.0.1", 
    "abc.def.gha.bcd",
    "random text 10.0.0.1 more text"
]

# Loop through the IP addresses and check if they match the regex
for ip in ip_addresses:
    matches = re.findall(ip_regex, ip)
    if matches:
        print(f"Found IP address: {matches[0]}")
    else:
        print(f"{ip} does not match the pattern.")
