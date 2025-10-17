# import doctest
# def calculate_tax(salary_input=None):
#     """
#     计算个人所得税
#
#     >>> calculate_tax("3000")
#     0.0
#     >>> calculate_tax("8000")
#     90.0
#     >>> calculate_tax("20000")
#     1590.0
#     >>> calculate_tax("-1000")
#     'ERROR'
#     >>> calculate_tax("abc")
#     'ERROR'
#     >>> calculate_tax("100000")
#     27590.0
#     """
#     # 如果提供了参数，用于测试；否则从输入获取
#     if salary_input is not None:
#         input_str = salary_input
#     else:
#         input_str = input()
#
#     try:
#         income = float(input_str.strip())
#     except:
#         if salary_input is not None:
#             return "ERROR"
#         else:
#             print("ERROR")
#             return
#
#     if income < 0:
#         if salary_input is not None:
#             return "ERROR"
#         else:
#             print("ERROR")
#             return
#
#     taxable = income - 5000
#     if taxable <= 0:
#         tax = 0.0
#     elif taxable <= 3000:
#         tax = taxable * 0.03
#     elif taxable <= 12000:
#         tax = 3000 * 0.03 + (taxable - 3000) * 0.10
#     elif taxable <= 25000:
#         tax = 3000 * 0.03 + 9000 * 0.10 + (taxable - 12000) * 0.20
#     elif taxable <= 35000:
#         tax = 3000 * 0.03 + 9000 * 0.10 + 13000 * 0.20 + (taxable - 25000) * 0.25
#     elif taxable <= 55000:
#         tax = 3000 * 0.03 + 9000 * 0.10 + 13000 * 0.20 + 10000 * 0.25 + (taxable - 35000) * 0.30
#     elif taxable <= 80000:
#         tax = 3000 * 0.03 + 9000 * 0.10 + 13000 * 0.20 + 10000 * 0.25 + 20000 * 0.30 + (taxable - 55000) * 0.35
#     else:
#         tax = 3000 * 0.03 + 9000 * 0.10 + 13000 * 0.20 + 10000 * 0.25 + 20000 * 0.30 + 25000 * 0.35 + (
#                     taxable - 80000) * 0.45
#
#     result = round(tax, 1)
#
#     if salary_input is not None:#如果用户未输入,执行测试用例
#         return result
#     else:
#         print(f"{result:.1f}")
# if __name__ == "__main__":
#     print("=" * 50)
#     calculate_tax()
#     print("=" * 50)
#     print("doctest测试:")
#     doctest.testmod(verbose=True)
#     print("=" * 50)
#     print("班级：软工一班")
#     print("姓名：蔡东兴")
#     print("学号：2415304133")


