# l = [6,2,5,6,1,5,4]

# res = []
# for i in range(1,max(l) + 1):
#     count = 0
#     max_rect = []
#     for j in range(len(l)):
#         if l[j] >= i:
#             count += 1
#         else:
#             count = 0
#         max_rect.append(count * i)
#     res.append(max(max_rect))
# print(max(res))

#O(n^2) approach for O(n) approach use monotonic stack 