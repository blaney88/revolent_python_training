# pupils_file = open("pupils.txt")
# names = pupils_file.readlines()
# pupils_file.close()


# exam_results_file = open("exam_results.txt", "w")
# for name in names:
#     name = name.strip()
#     while True:
#         try:
#             result = input(f"Enter exam result for {name}: ")
#             result = int(result)
#             exam_results_file.write(f"{name},{result}\n")
#     exam_results_file.close()