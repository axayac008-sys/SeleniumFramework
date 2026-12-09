import openpyxl

wb=openpyxl.load_workbook("C:\\Users\\good day\\PycharmProjects\\PythonProject2\\TestData\\SwagLag1.xlsx")
sh=wb["Sheet1"]

rowsize=sh.max_row
print(rowsize)

closize=sh.max_column
print(closize)
print("--------------------------------------------------------")
print(sh["A1"].value)
print(sh["A2"].value)
print(sh["A3"].value)
print(sh["B1"].value)
print(sh["B2"].value)
print(sh["B3"].value)
print("--------------------------------------------------------")
cellvalue=sh.cell(1,1).value
print(cellvalue)

cellvalue2=sh.cell(1,2).value
print(cellvalue2)

cellvalue3=sh.cell(2,1).value
print(cellvalue3)

cellvalue4=sh.cell(2,2).value
print(cellvalue4)
print("--------------------------------------------------------")

int_value = int(cellvalue4)
print(int_value)