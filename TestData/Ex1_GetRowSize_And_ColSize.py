import openpyxl

wb=openpyxl.load_workbook("C:\\Users\\good day\\PycharmProjects\\PythonProject2\\TestData\\SwagLag1.xlsx")
sh=wb['Sheet1']

rowsize=sh.max_row
print(rowsize)

colsize=sh.max_column
print(colsize)