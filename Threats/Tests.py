from scanner import Scan_Ports
from scanner import Parallel_scan

testcase_1 : tuple = (1, 65500) 
'''
testcase_2 : tuple = (1024, 2048)
testcase_3 : tuple = (2048 ,4096)

'''

Parallel_scan("172.30.89.29", *testcase_1, max_threads= 10)

'''

Scan_Ports("172.30.89.29", *testcase_2)
Scan_Ports("172.30.89.29", *testcase_3)

'''