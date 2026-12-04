# def combine_lists(list1, list2):
#         combined = list1 + list2
#         print(combined)
#
#
# a = [1,2 ,3]
# b = [4,5,6]
# combine_lists(a,b)
# combine_lists(a,b)


# #ex2
# def print_common_elements(list1, list2):
#     for element in list1:
#         if element in list2:
#             print(element)
#
#
# a = [1,2,3,4 ,5,6]
# b = {5,6,7,8,9,10}
# print_common_elements(a,b)

#
# def is_palindrome(lst):
#    reverse_lst = lst[::-1]
#    for i in lst:
#        reverse_lst.insert(0, i)
#    if lst == reverse_lst:
#        print("Palindrome")
#    else:
#        print("Not Palindrome")



#
# def second_largest(arr):
#     largest = max(arr)
#     second = None
#     for num in arr:
#         if num != largest:
#             if second is None or num > second:
#                 second = num
#     return second
#
# a = [10, 1, 8, 10,2]
#
# print(second_largest(a))

#
#
# def filter_range(lst):
#     new_lst = []
#     for num in lst:
#         if num >= 10 and num <= 50:
#             new_lst.append(num)
#         return new_lst
# a = [5, 10, 33 ,8 , 200, 45, 21]
# print(filter_range(a))