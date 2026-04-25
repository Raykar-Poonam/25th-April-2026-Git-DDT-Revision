import openpyxl


def row_num(filename, sheet):
    Excel_File = openpyxl.load_workbook(filename)
    Sheet = Excel_File[sheet]
    return Sheet.max_row


def readData(filename, sheet, row_num, column_rum):
    Excel_File = openpyxl.load_workbook(filename)
    Sheet = Excel_File[sheet]
    return Sheet.cell(row=row_num, column=column_rum).value


def writeData(filename, sheet, row_num, column_num, data):
    Excel_File = openpyxl.load_workbook(filename)
    Sheet = Excel_File[sheet]
    Sheet.cell(row=row_num, column=column_num).value = data
    Excel_File.save(filename)
