# Script that imports both modules, calls the function and writes results to a file

import module1
import module2
g = module1.find_two_smallest(module2.list1)
s = module1.find_two_smallest(module2.list2)
o = module1.find_two_smallest(module2.list3)
m = module1.find_two_smallest(module2.list4)
all_results = [g, s, o, m]
file = open("result.txt", "w")
for r in all_results:
    file.write(str(r))
file.close()