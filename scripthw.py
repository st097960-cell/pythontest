import module1
import module2
x = module1.find_two_smallest(module2.list1)
v = module1.find_two_smallest(module2.list2)
d = module1.find_two_smallest(module2.list3)
k = module1.find_two_smallest(module2.list4)
all_results = [x, v, d, k]
file = open("result.txt", "w")
for r in all_results:
    file.write(str(r))
file.close()