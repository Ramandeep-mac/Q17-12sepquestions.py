Python 3.13.7 (v3.13.7:bcee1c32211, Aug 14 2025, 19:10:51) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.
>>> # Write a python program to find the sum of digits of a given number. 
... 
... n = 12345
... sum = 0
... 
... while n > 0:
...     sum += n % 10  
...     n //= 10       
