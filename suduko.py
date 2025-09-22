#Joel Wickert                 9-18-2025
#Suduko, 9x9 puzzle game

import random
def row1full():
    global row11
    global row12
    global row13
    global row14
    global row15
    global row16
    global row17
    global row18
    global row19
    global row1
    global row1final
    row1options = ["1","2","3","4","5","6","7","8","9"]
    row11 = random.choice(row1options)
    row1options.remove(row11)
    row12 = random.choice(row1options)
    row1options.remove(row12)
    row13 = random.choice(row1options)
    row1options.remove(row13)
    row14 = random.choice(row1options)
    row1options.remove(row14)
    row15 = random.choice(row1options)
    row1options.remove(row15)
    row16 = random.choice(row1options)
    row1options.remove(row16)
    row17 = random.choice(row1options)
    row1options.remove(row17)
    row18 = random.choice(row1options)
    row1options.remove(row18)
    row19 = random.choice(row1options)
    row1 = [row11, row12, row13, row14, row15, row16, row17, row18, row19]
    row1final = ' '.join(row1)
    #print(row1final)

def row2full():
    global row21
    global row22
    global row23
    global row24
    global row25
    global row26
    global row27
    global row28
    global row29
    global row2
    global row2final
    row2options = ["1","2","3","4", "5","6","7","8","9"]
    # row21: not equal to row11
    valid21 = [x for x in row2options if x != row11 and x != row12 and x != row13]
    if not valid21:
        row2full()
        return
    row21 = random.choice(valid21)
    # row22: not equal to row12, row21
    valid22 = [x for x in row2options if x != row12 and x != row21 and x != row11 and x != row13]
    if not valid22:
        row2full()
        return
    row22 = random.choice(valid22)
    # row23: not equal to row13, row22, row21
    valid23 = [x for x in row2options if x != row13 and x != row22 and x != row21 and x != row11 and x != row12]
    if not valid23:
        row2full()
        return
    row23 = random.choice(valid23)
    # row24: not equal to row14, row23, row22, row21
    valid24 = [x for x in row2options if x != row14 and x != row23 and x != row22 and x != row21 and x != row15 and x != row16]
    if not valid24:
        row2full()
        return
    row24 = random.choice(valid24)
    valid25 = [x for x in row2options if x != row15 and x != row24 and x != row23 and x != row22 and x != row21 and x != row16 and x != row14]
    if not valid25:
        row2full()
        return
    row25 = random.choice(valid25)
    valid26 = [x for x in row2options if x != row16 and x != row25 and x != row24 and x != row23 and x != row22 and x != row21 and x != row15 and x != row14]
    if not valid26:
        row2full()
        return
    row26 = random.choice(valid26)
    valid27 = [x for x in row2options if x != row17 and x != row26 and x != row25 and x != row24 and x != row23 and x != row22 and x != row21 and x != row18 and x != row19]
    if not valid27:
        row2full()
        return
    row27 = random.choice(valid27)
    valid28 = [x for x in row2options if x != row18 and x != row27 and x != row26 and x != row25 and x != row24 and x != row23 and x != row22 and x != row21 and x != row17 and x != row19]
    if not valid28:
        row2full()
        return
    row28 = random.choice(valid28)
    valid29 = [x for x in row2options if x != row19 and x != row28 and x != row27 and x != row26 and x != row25 and x != row24 and x != row23 and x != row22 and x != row21 and x != row17 and x != row18]
    if not valid29:
        row2full()
        return
    row29 = random.choice(valid29)
    row2 = [row21, row22, row23, row24, row25, row26, row27, row28, row29]
    row2final = ' '.join(row2)
    #print(row2final)

def row3full():
    global row31
    global row32
    global row33
    global row34
    global row35
    global row36
    global row37
    global row38
    global row39
    global row3
    global row3final
    row3options = ["1","2","3","4", "5","6","7","8","9"]
    # row31: not equal to row11, row21
    valid31 = [x for x in row3options if x != row11 and x != row21 and x != row12 and x != row13 and x != row22 and x != row23]
    if not valid31:
        row3full()
        return
    row31 = random.choice(valid31)
    # row32: not equal to row12, row22, row31
    valid32 = [x for x in row3options if x != row12 and x != row22 and x != row31 and x != row11 and x != row13 and x != row21 and x != row23]
    if not valid32:
        row3full()
        return
    row32 = random.choice(valid32)
    # row33: not equal to row13, row23, row31, row32
    valid33 = [x for x in row3options if x != row13 and x != row23 and x != row31 and x != row32 and x != row11 and x != row12 and x != row21 and x != row22]
    if not valid33:
        row3full()
        return
    row33 = random.choice(valid33)
    # row34: not equal to row14, row24, row31, row32, row33
    valid34 = [x for x in row3options if x != row14 and x != row24 and x != row31 and x != row32 and x != row33 and x != row15 and x != row16 and x != row25 and x != row26]
    if not valid34:
        row3full()
        return
    row34 = random.choice(valid34)
    valid35 = [x for x in row3options if x != row15 and x != row34 and x != row33 and x != row32 and x != row31 and x != row16 and x != row14 and x != row25 and x != row26 and x != row24]
    if not valid35:
        row3full()
        return
    row35 = random.choice(valid35)
    valid36 = [x for x in row3options if x != row16 and x != row35 and x != row34 and x != row33 and x != row32 and x != row31 and x != row15 and x != row14 and x != row26 and x != row25 and x != row24]
    if not valid36:
        row3full()
        return
    row36 = random.choice(valid36)
    valid37 = [x for x in row3options if x != row17 and x != row36 and x != row35 and x != row34 and x != row33 and x != row32 and x != row31 and x != row18 and x != row19 and x != row27 and x != row28 and x != row29]
    if not valid37:
        row3full()
        return
    row37 = random.choice(valid37)
    valid38 = [x for x in row3options if x != row18 and x != row37 and x != row36 and x != row35 and x != row34 and x != row33 and x != row32 and x != row31 and x != row17 and x != row19 and x != row28 and x != row27 and x != row29]
    if not valid38:
        row3full()
        return
    row38 = random.choice(valid38)
    valid39 = [x for x in row3options if x != row19 and x != row38 and x != row37 and x != row36 and x != row35 and x != row34 and x != row33 and x != row32 and x != row31 and x != row17 and x != row18 and x != row27 and x != row28 and x != row29]
    if not valid39:
        row3full()
        return
    row39 = random.choice(valid39)
    row3 = [row31, row32, row33, row34, row35, row36, row37, row38, row39]
    row3final = ' '.join(row3)
    #print(row3final)

def row4full():
    global row41
    global row42
    global row43
    global row44
    global row45
    global row46
    global row47
    global row48
    global row49
    global row4
    global row4final
    row4options = ["1","2","3","4", "5","6","7","8","9"]
    # row41: not equal to row11, row21, row31
    valid41 = [x for x in row4options if x != row11 and x != row21 and x != row31]
    if not valid41:
        row4full()
        return
    row41 = random.choice(valid41)
    # row42: not equal to row12, row22, row32, row41
    valid42 = [x for x in row4options if x != row12 and x != row22 and x != row32 and x != row41]
    if not valid42:
        row4full()
        return
    row42 = random.choice(valid42)
    # row43: not equal to row13, row23, row33, row41, row42
    valid43 = [x for x in row4options if x != row13 and x != row23 and x != row33 and x != row41 and x != row42]
    if not valid43:
        row4full()
        return
    row43 = random.choice(valid43)
    # row44: not equal to row14, row24, row34, row41, row42, row43
    valid44 = [x for x in row4options if x != row14 and x != row24 and x != row34 and x != row41 and x != row42 and x != row43]
    if not valid44:
        row4full()
        return
    row44 = random.choice(valid44)
    valid45 = [x for x in row4options if x != row15 and x != row25 and x != row35 and x != row41 and x != row42 and x != row43 and x != row44]
    if not valid45:
        row4full()
        return
    row45 = random.choice(valid45)
    valid46 = [x for x in row4options if x != row16 and x != row26 and x != row36 and x != row41 and x != row42 and x != row43 and x != row44 and x != row45]
    if not valid46:
        row4full()
        return
    row46 = random.choice(valid46)
    valid47 = [x for x in row4options if x != row17 and x != row27 and x != row37 and x != row41 and x != row42 and x != row43 and x != row44 and x != row45 and x != row46]
    if not valid47:
        row4full()
        return
    row47 = random.choice(valid47)
    valid48 = [x for x in row4options if x != row18 and x != row28 and x != row38 and x != row41 and x != row42 and x != row43 and x != row44 and x != row45 and x != row46 and x != row47]
    if not valid48:
        row4full()
        return
    row48 = random.choice(valid48)
    valid49 = [x for x in row4options if x != row19 and x != row29 and x != row39 and x != row41 and x != row42 and x != row43 and x != row44 and x != row45 and x != row46 and x != row47 and x != row48]
    if not valid49:
        row4full()
        return
    row49 = random.choice(valid49)
    row4 = [row41, row42, row43, row44, row45, row46, row47, row48, row49]
    row4final = ' '.join(row4)
    #print(row4final)

def row5full():
    global row51
    global row52
    global row53
    global row54
    global row55
    global row56
    global row57
    global row58
    global row59
    global row5
    global row5final
    row5options = ["1","2","3","4", "5","6","7","8","9"]
    valid51 = [x for x in row5options if x != row11 and x != row21 and x != row31 and x != row41 and x != row42 and x != row43]
    if not valid51:
        row5full()
        return
    row51 = random.choice(valid51)
    valid52 = [x for x in row5options if x != row12 and x != row22 and x != row32 and x != row42 and x != row41 and x != row43 and x != row51]
    if not valid52:
        row5full()
        return
    row52 = random.choice(valid52)
    valid53 = [x for x in row5options if x != row13 and x != row23 and x != row33 and x != row43 and x != row41 and x != row42 and x != row51 and x != row52]
    if not valid53:
        row5full()
        return
    row53 = random.choice(valid53)
    valid54 = [x for x in row5options if x != row14 and x != row24 and x != row34 and x != row44 and x != row45 and x != row46 and x != row51 and x != row52 and x != row53]
    if not valid54:
        row5full()
        return
    row54 = random.choice(valid54)
    valid55 = [x for x in row5options if x != row15 and x != row25 and x != row35 and x != row45 and x != row44 and x != row46 and x != row51 and x != row52 and x != row53 and x != row54]
    if not valid55:
        row5full()
        return
    row55 = random.choice(valid55)
    valid56 = [x for x in row5options if x != row16 and x != row26 and x != row36 and x != row46 and x != row44 and x != row45 and x != row51 and x != row52 and x != row53 and x != row54 and x != row55]
    if not valid56:
        row5full()
        return
    row56 = random.choice(valid56)
    valid57 = [x for x in row5options if x != row17 and x != row27 and x != row37 and x != row47 and x != row48 and x != row49 and x != row51 and x != row52 and x != row53 and x != row54 and x != row55 and x != row56]
    if not valid57:
        row5full()
        return
    row57 = random.choice(valid57)
    valid58 = [x for x in row5options if x != row18 and x != row28 and x != row38 and x != row48 and x != row47 and x != row49 and x != row51 and x != row52 and x != row53 and x != row54 and x != row55 and x != row56 and x != row57]
    if not valid58:
        row5full()
        return
    row58 = random.choice(valid58)
    valid59 = [x for x in row5options if x != row19 and x != row29 and x != row39 and x != row49 and x != row47 and x != row48 and x != row51 and x != row52 and x != row53 and x != row54 and x != row55 and x != row56 and x != row57 and x != row58]
    if not valid59:
        row5full()
        return
    row59 = random.choice(valid59)
    row5 = [row51, row52, row53, row54, row55, row56, row57, row58, row59]
    row5final = ' '.join(row5)
    #print(row5final)

def row6full():
    global row61
    global row62
    global row63
    global row64
    global row65
    global row66
    global row67
    global row68
    global row69
    global row6
    global row6final
    row6options = ["1","2","3","4", "5","6","7","8","9"]
    valid61 = [x for x in row6options if x != row11 and x != row21 and x != row31 and x != row41 and x != row51 and x != row52 and x != row53 and x != row42 and x != row43]
    if not valid61:
        row6full()
        return
    row61 = random.choice(valid61)
    valid62 = [x for x in row6options if x != row12 and x != row22 and x != row32 and x != row42 and x != row52 and x != row51 and x != row53 and x != row61 and x != row41 and x != row43]
    if not valid62:
        row6full()
        return
    row62 = random.choice(valid62)
    valid63 = [x for x in row6options if x != row13 and x != row23 and x != row33 and x != row43 and x != row53 and x != row51 and x != row52 and x != row61 and x != row62 and x != row41 and x != row42]
    if not valid63:
        row6full()
        return
    row63 = random.choice(valid63)
    valid64 = [x for x in row6options if x != row14 and x != row24 and x != row34 and x != row44 and x != row54 and x != row55 and x != row56 and x != row61 and x != row62 and x != row63 and x != row45 and x != row46]
    if not valid64:
        row6full()
        return
    row64 = random.choice(valid64)
    valid65 = [x for x in row6options if x != row15 and x != row25 and x != row35 and x != row45 and x != row55 and x != row54 and x != row56 and x != row61 and x != row62 and x != row63 and x != row64 and x != row46 and x != row44]
    if not valid65:
        row6full()
        return
    row65 = random.choice(valid65)
    valid66 = [x for x in row6options if x != row16 and x != row26 and x != row36 and x != row46 and x != row56 and x != row54 and x != row55 and x != row61 and x != row62 and x != row63 and x != row64 and x != row65 and x != row44 and x != row45]
    if not valid66:
        row6full()
        return
    row66 = random.choice(valid66)
    valid67 = [x for x in row6options if x != row17 and x != row27 and x != row37 and x != row47 and x != row57 and x != row58 and x != row59 and x != row61 and x != row62 and x != row63 and x != row64 and x != row65 and x != row66 and x != row48 and x != row49]
    if not valid67:
        row6full()
        return
    row67 = random.choice(valid67)
    valid68 = [x for x in row6options if x != row18 and x != row28 and x != row38 and x != row48 and x != row58 and x != row57 and x != row59 and x != row61 and x != row62 and x != row63 and x != row64 and x != row65 and x != row66 and x != row67 and x != row49 and x != row47]
    if not valid68:
        row6full()
        return
    row68 = random.choice(valid68)
    valid69 = [x for x in row6options if x != row19 and x != row29 and x != row39 and x != row49 and x != row59 and x != row57 and x != row58 and x != row61 and x != row62 and x != row63 and x != row64 and x != row65 and x != row66 and x != row67 and x != row68 and x != row47 and x != row48]
    if not valid69:
        row6full()
        return
    row69 = random.choice(valid69)
    row6 = [row61, row62, row63, row64, row65, row66, row67, row68, row69]
    row6final = ' '.join(row6)
    #print(row6final)

def row7full():
    global row71
    global row72
    global row73
    global row74
    global row75
    global row76
    global row77
    global row78
    global row79
    global row7
    global row7final
    row7options = ["1","2","3","4", "5","6","7","8","9"]
    valid71 = [x for x in row7options if x != row11 and x != row21 and x != row31 and x != row41 and x != row51 and x != row61]
    if not valid71:
        row7full()
        return
    row71 = random.choice(valid71)
    valid72 = [x for x in row7options if x != row12 and x != row22 and x != row32 and x != row42 and x != row52 and x != row62 and x != row71]
    if not valid72:
        row7full()
        return
    row72 = random.choice(valid72)
    valid73 = [x for x in row7options if x != row13 and x != row23 and x != row33 and x != row43 and x != row53 and x != row63 and x != row71 and x != row72]
    if not valid73:
        row7full()
        return
    row73 = random.choice(valid73)
    valid74 = [x for x in row7options if x != row14 and x != row24 and x != row34 and x != row44 and x != row54 and x != row64 and x != row71 and x != row72 and x != row73]
    if not valid74:
        row7full()
        return
    row74 = random.choice(valid74)
    valid75 = [x for x in row7options if x != row15 and x != row25 and x != row35 and x != row45 and x != row55 and x != row65 and x != row71 and x != row72 and x != row73 and x != row74]
    if not valid75:
        row7full()
        return
    row75 = random.choice(valid75)
    valid76 = [x for x in row7options if x != row16 and x != row26 and x != row36 and x != row46 and x != row56 and x != row66 and x != row71 and x != row72 and x != row73 and x != row74 and x != row75]
    if not valid76:
        row7full()
        return
    row76 = random.choice(valid76)
    valid77 = [x for x in row7options if x != row17 and x != row27 and x != row37 and x != row47 and x != row57 and x != row67 and x != row71 and x != row72 and x != row73 and x != row74 and x != row75 and x != row76]
    if not valid77:
        row7full()
        return
    row77 = random.choice(valid77)
    valid78 = [x for x in row7options if x != row18 and x != row28 and x != row38 and x != row48 and x != row58 and x != row68 and x != row71 and x != row72 and x != row73 and x != row74 and x != row75 and x != row76 and x != row77]
    if not valid78:
        row7full()
        return
    row78 = random.choice(valid78)
    valid79 = [x for x in row7options if x != row19 and x != row29 and x != row39 and x != row49 and x != row59 and x != row69 and x != row71 and x != row72 and x != row73 and x != row74 and x != row75 and x != row76 and x != row77 and x != row78]
    if not valid79:
        row7full()
        return
    row79 = random.choice(valid79)
    row7 = [row71, row72, row73, row74, row75, row76, row77, row78, row79]
    row7final = ' '.join(row7)
    #print(row7final)

def row8full():
    global row81
    global row82
    global row83
    global row84
    global row85
    global row86
    global row87
    global row88
    global row89
    global row8
    global row8final
    row8options = ["1","2","3","4", "5","6","7","8","9"]
    valid81 = [x for x in row8options if x != row11 and x != row21 and x != row31 and x != row41 and x != row51 and x != row61 and x != row71 and x != row72 and x != row73]
    if not valid81:
        row8full()
        return
    row81 = random.choice(valid81)
    valid82 = [x for x in row8options if x != row12 and x != row22 and x != row32 and x != row42 and x != row52 and x != row62 and x != row72 and x != row71 and x != row73 and x != row81]
    if not valid82:
        row8full()
        return
    row82 = random.choice(valid82)
    valid83 = [x for x in row8options if x != row13 and x != row23 and x != row33 and x != row43 and x != row53 and x != row63 and x != row73 and x != row71 and x != row72 and x != row81 and x != row82]
    if not valid83:
        row8full()
        return
    row83 = random.choice(valid83)
    valid84 = [x for x in row8options if x != row14 and x != row24 and x != row34 and x != row44 and x != row54 and x != row64 and x != row74 and x != row75 and x != row76 and x != row81 and x != row82 and x != row83]
    if not valid84:
        row8full()
        return
    row84 = random.choice(valid84)
    valid85 = [x for x in row8options if x != row15 and x != row25 and x != row35 and x != row45 and x != row55 and x != row65 and x != row75 and x != row74 and x != row76 and x != row81 and x != row82 and x != row83 and x != row84]
    if not valid85:
        row8full()
        return
    row85 = random.choice(valid85)
    valid86 = [x for x in row8options if x != row16 and x != row26 and x != row36 and x != row46 and x != row56 and x != row66 and x != row76 and x != row74 and x != row75 and x != row81 and x != row82 and x != row83 and x != row84 and x != row85]
    if not valid86:
        row8full()
        return
    row86 = random.choice(valid86)
    valid87 = [x for x in row8options if x != row17 and x != row27 and x != row37 and x != row47 and x != row57 and x != row67 and x != row77 and x != row78 and x != row79 and x != row81 and x != row82 and x != row83 and x != row84 and x != row85 and x != row86]
    if not valid87:
        row8full()
        return
    row87 = random.choice(valid87)
    valid88 = [x for x in row8options if x != row18 and x != row28 and x != row38 and x != row48 and x != row58 and x != row68 and x != row78 and x != row77 and x != row79 and x != row81 and x != row82 and x != row83 and x != row84 and x != row85 and x != row86 and x != row87]
    if not valid88:
        row8full()
        return
    row88 = random.choice(valid88)
    valid89 = [x for x in row8options if x != row19 and x != row29 and x != row39 and x != row49 and x != row59 and x != row69 and x != row79 and x != row77 and x != row78 and x != row81 and x != row82 and x != row83 and x != row84 and x != row85 and x != row86 and x != row87 and x != row88]
    if not valid89:
        row8full()
        return
    row89 = random.choice(valid89)
    row8 = [row81, row82, row83, row84, row85, row86, row87, row88, row89]
    row8final = ' '.join(row8)
    #print(row8final)

def row9full():
    global row91
    global row92
    global row93
    global row94
    global row95
    global row96
    global row97
    global row98
    global row99
    global row9
    global row9final
    row9options = ["1","2","3","4", "5","6","7","8","9"]
    valid91 = [x for x in row9options if x != row11 and x != row21 and x != row31 and x != row41 and x != row51 and x != row61 and x != row71 and x != row81 and x != row82 and x != row83 and x != row72 and x != row73]
    if not valid91:
        row9full()
        return
    row91 = random.choice(valid91)
    valid92 = [x for x in row9options if x != row12 and x != row22 and x != row32 and x != row42 and x != row52 and x != row62 and x != row72 and x != row82 and x != row81 and x != row83 and x != row91 and x!= row71 and x != row73]
    if not valid92:
        row9full()
        return
    row92 = random.choice(valid92)
    valid93 = [x for x in row9options if x != row13 and x != row23 and x != row33 and x != row43 and x != row53 and x != row63 and x != row73 and x != row83 and x != row81 and x != row82 and x != row91 and x != row92 and x != row71 and x != row72]
    if not valid93:
        row9full()
        return
    row93 = random.choice(valid93)
    valid94 = [x for x in row9options if x != row14 and x != row24 and x != row34 and x != row44 and x != row54 and x != row64 and x != row74 and x != row84 and x != row85 and x != row86 and x != row91 and x != row92 and x != row93 and x != row75 and x != row76]
    if not valid94:
        row9full()
        return
    row94 = random.choice(valid94)
    valid95 = [x for x in row9options if x != row15 and x != row25 and x != row35 and x != row45 and x != row55 and x != row65 and x != row75 and x != row85 and x != row84 and x != row86 and x != row91 and x != row92 and x != row93 and x != row94 and x != row76 and x != row74]
    if not valid95:
        row9full()
        return
    row95 = random.choice(valid95)
    valid96 = [x for x in row9options if x != row16 and x != row26 and x != row36 and x != row46 and x != row56 and x != row66 and x != row76 and x != row86 and x != row84 and x != row85 and x != row91 and x != row92 and x != row93 and x != row94 and x != row95 and x != row74 and x != row75]
    if not valid96:
        row9full()
        return
    row96 = random.choice(valid96)
    valid97 = [x for x in row9options if x != row17 and x != row27 and x != row37 and x != row47 and x != row57 and x != row67 and x != row77 and x != row87 and x != row88 and x != row89 and x != row91 and x != row92 and x != row93 and x != row94 and x != row95 and x != row96 and x != row78 and x != row79]
    if not valid97:
        row9full()
        return
    row97 = random.choice(valid97)
    valid98 = [x for x in row9options if x != row18 and x != row28 and x != row38 and x != row48 and x != row58 and x != row68 and x != row78 and x != row88 and x != row87 and x != row89 and x != row91 and x != row92 and x != row93 and x != row94 and x != row95 and x != row96 and x != row97 and x != row79]
    if not valid98:
        row9full()
        return
    row98 = random.choice(valid98)
    valid99 = [x for x in row9options if x != row19 and x != row29 and x != row39 and x != row49 and x != row59 and x != row69 and x != row79 and x != row89 and x != row87 and x != row88 and x != row91 and x != row92 and x != row93 and x != row94 and x != row95 and x != row96 and x != row97 and x != row98]
    if not valid99:
        row9full()
        return
    row99 = random.choice(valid99)
    row9 = [row91, row92, row93, row94, row95, row96, row97, row98, row99]
    row9final = ' '.join(row9)
    #print(row9final)




def setup():
    row1full()
    row2full()
    row3full()
    row4full()
    row5full()
    row6full()
    row7full()
    row8full()
    row9full()
    print()
    print("Welcome to Suduko!")
    print("You will be given a 9x9 grid with some numbers filled in.")
    print("Your goal is to fill in the missing numbers so that each row and column contains the numbers 1-9 exactly once.")
    print("You will be prompted to select a column (A-I), a row (1-9), and a value (1-9) to fill in the grid")
    print("Good Luck!")




def starting_rows():
    global startingrow1
    global startingrow2
    global startingrow3
    global startingrow4
    global startingrow5
    global startingrow6
    global startingrow7
    global startingrow8
    global startingrow9
    startingrow1 = ["_"] * len(row1)
    options = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    selection1 = random.choice(options)
    selection2 = random.choice([x for x in options if x != selection1])
    selection3 = random.choice([x for x in options if x != selection1 and x != selection2])
    selection4 = random.choice([x for x in options if x != selection1 and x != selection2 and x != selection3])
    selection5 = random.choice([x for x in options if x != selection1 and x != selection2 and x != selection3 and x != selection4])
    for i in (selection1, selection2, selection3, selection4, selection5):
        startingrow1[i] = row1[i]
    startingrow2 = ["_"] * len(row2)
    options = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    selection1 = random.choice(options)
    selection2 = random.choice([x for x in options if x != selection1])
    selection3 = random.choice([x for x in options if x != selection1 and x != selection2])
    selection4 = random.choice([x for x in options if x != selection1 and x != selection2 and x != selection3])
    selection5 = random.choice([x for x in options if x != selection1 and x != selection2 and x != selection3 and x != selection4])
    for i in (selection1, selection2, selection3, selection4, selection5):
        startingrow2[i] = row2[i]
    startingrow3 = ["_"] * len(row3)
    options = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    selection1 = random.choice(options)
    selection2 = random.choice([x for x in options if x != selection1])
    selection3 = random.choice([x for x in options if x != selection1 and x != selection2])
    selection4 = random.choice([x for x in options if x != selection1 and x != selection2 and x != selection3])
    selection5 = random.choice([x for x in options if x != selection1 and x != selection2 and x != selection3 and x != selection4])
    for i in (selection1, selection2, selection3, selection4, selection5):
        startingrow3[i] = row3[i]
    startingrow4 = ["_"] * len(row4)
    options = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    selection1 = random.choice(options)
    selection2 = random.choice([x for x in options if x != selection1])
    selection3 = random.choice([x for x in options if x != selection1 and x != selection2])
    selection4 = random.choice([x for x in options if x != selection1 and x != selection2 and x != selection3])
    selection5 = random.choice([x for x in options if x != selection1 and x != selection2 and x != selection3 and x != selection4])
    for i in (selection1, selection2, selection3, selection4, selection5):
        startingrow4[i] = row4[i]
    startingrow5 = ["_"] * len(row5)
    options = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    selection1 = random.choice(options)
    selection2 = random.choice([x for x in options if x != selection1])
    selection3 = random.choice([x for x in options if x != selection1 and x != selection2])
    selection4 = random.choice([x for x in options if x != selection1 and x != selection2 and x != selection3])
    selection5 = random.choice([x for x in options if x != selection1 and x != selection2 and x != selection3 and x != selection4])
    for i in (selection1, selection2, selection3, selection4, selection5):
        startingrow5[i] = row5[i]
    startingrow6 = ["_"] * len(row6)
    options = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    selection1 = random.choice(options)
    selection2 = random.choice([x for x in options if x != selection1])
    selection3 = random.choice([x for x in options if x != selection1 and x != selection2])
    selection4 = random.choice([x for x in options if x != selection1 and x != selection2 and x != selection3])
    selection5 = random.choice([x for x in options if x != selection1 and x != selection2 and x != selection3 and x != selection4])
    for i in (selection1, selection2, selection3, selection4, selection5):
        startingrow6[i] = row6[i]
    startingrow7 = ["_"] * len(row7)
    options = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    selection1 = random.choice(options)
    selection2 = random.choice([x for x in options if x != selection1])
    selection3 = random.choice([x for x in options if x != selection1 and x != selection2])
    selection4 = random.choice([x for x in options if x != selection1 and x != selection2 and x != selection3])
    selection5 = random.choice([x for x in options if x != selection1 and x != selection2 and x != selection3 and x != selection4])
    for i in (selection1, selection2, selection3, selection4, selection5):
        startingrow7[i] = row7[i]
    startingrow8 = ["_"] * len(row8)
    options = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    selection1 = random.choice(options)
    selection2 = random.choice([x for x in options if x != selection1])
    selection3 = random.choice([x for x in options if x != selection1 and x != selection2])
    selection4 = random.choice([x for x in options if x != selection1 and x != selection2 and x != selection3])
    selection5 = random.choice([x for x in options if x != selection1 and x != selection2 and x != selection3 and x != selection4])
    for i in (selection1, selection2, selection3, selection4, selection5):
        startingrow8[i] = row8[i]
    startingrow9 = ["_"] * len(row9)
    options = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    selection1 = random.choice(options)
    selection2 = random.choice([x for x in options if x != selection1])
    selection3 = random.choice([x for x in options if x != selection1 and x != selection2])
    selection4 = random.choice([x for x in options if x != selection1 and x != selection2 and x != selection3])
    selection5 = random.choice([x for x in options if x != selection1 and x != selection2 and x != selection3 and x != selection4])
    for i in (selection1, selection2, selection3, selection4, selection5):
        startingrow9[i] = row9[i]
    startingrow1.insert(3, "|")
    startingrow1.insert(7, "|")
    startingrow2.insert(3, "|")
    startingrow2.insert(7, "|")
    startingrow3.insert(3, "|")
    startingrow3.insert(7, "|")
    startingrow4.insert(3, "|")
    startingrow4.insert(7, "|")
    startingrow5.insert(3, "|")
    startingrow5.insert(7, "|")
    startingrow6.insert(3, "|")
    startingrow6.insert(7, "|")
    startingrow7.insert(3, "|")
    startingrow7.insert(7, "|")
    startingrow8.insert(3, "|")
    startingrow8.insert(7, "|")
    startingrow9.insert(3, "|")
    startingrow9.insert(7, "|")
    print()
    print("A B C   D E F   G H I")
    print(' '.join(startingrow1))
    print(' '.join(startingrow2))
    print(' '.join(startingrow3))
    print("─────────────────────")
    print(' '.join(startingrow4))
    print(' '.join(startingrow5))
    print(' '.join(startingrow6))
    print("─────────────────────")
    print(' '.join(startingrow7))
    print(' '.join(startingrow8))
    print(' '.join(startingrow9))


def current_game():
    global startingrow1
    global startingrow2
    global startingrow3
    global startingrow4
    global startingrow5
    global startingrow6
    global startingrow7
    global startingrow8
    global startingrow9
    startingrow1.remove("|")
    startingrow1.remove("|")
    startingrow2.remove("|")
    startingrow2.remove("|")
    startingrow3.remove("|")
    startingrow3.remove("|")
    startingrow4.remove("|")
    startingrow4.remove("|")
    startingrow5.remove("|")
    startingrow5.remove("|")
    startingrow6.remove("|")
    startingrow6.remove("|")
    startingrow7.remove("|")
    startingrow7.remove("|")
    startingrow8.remove("|")
    startingrow8.remove("|")
    startingrow9.remove("|")
    startingrow9.remove("|")
    print()
    columnselection = input("Select the column you want to fill in: A, B, C, D, E, F, G, H, or I: ")
    col = columnselection.upper()
    if col == "A":
        actual_selection = 0
    elif col == "B":
        actual_selection = 1
    elif col == "C":
        actual_selection = 2
    elif col == "D":
        actual_selection = 3
    elif col == "E":
        actual_selection = 4
    elif col == "F":
        actual_selection = 5
    elif col == "G":
        actual_selection = 6
    elif col == "H":
        actual_selection = 7
    elif col == "I":
        actual_selection = 8
    else:
        print("Invalid input, please try again.")
        current_game()
        return
    rowselection = input("Select the row you want to fill in from top to bottom: 1, 2, 3, 4, 5, 6, 7, 8, or 9 (or [r] to reselect): ")
    value = input("Select the value you want to put in that spot: 1, 2, 3, 4, 5, 6, 7, 8, or 9 (or [r] to reselect): ")
    if rowselection.lower() == "r" or value.lower() == "r":
        current_game()
        return
    if value not in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
        print("Invalid input, please try again.")
        current_game()
        return
    if rowselection == "1":
        if row1[actual_selection] == value:
            print("Correct!")
            startingrow1[actual_selection] = value
        else:
            print("Incorrect, please try again.")
            current_game()
            return
    elif rowselection == "2":
        if row2[actual_selection] == value:
            print("Correct!")
            startingrow2[actual_selection] = value
        else:
            print("Incorrect, please try again.")
            current_game()
            return
    elif rowselection == "3":
        if row3[actual_selection] == value:
            print("Correct!")
            startingrow3[actual_selection] = value
        else:
            print("Incorrect, please try again.")
            current_game()
            return
    elif rowselection == "4":
        if row4[actual_selection] == value:
            print("Correct!")
            startingrow4[actual_selection] = value
        else:
            print("Incorrect, please try again.")
            current_game()
            return
    elif rowselection == "5":
        if row5[actual_selection] == value:
            print("Correct!")
            startingrow5[actual_selection] = value
        else:
            print("Incorrect, please try again.")
            current_game()
            return
    elif rowselection == "6":
        if row6[actual_selection] == value:
            print("Correct!")
            startingrow6[actual_selection] = value
        else:
            print("Incorrect, please try again.")
            current_game()
            return
    elif rowselection == "7":
        if row7[actual_selection] == value:
            print("Correct!")
            startingrow7[actual_selection] = value
        else:
            print("Incorrect, please try again.")
            current_game()
            return
    elif rowselection == "8":
        if row8[actual_selection] == value:
            print("Correct!")
            startingrow8[actual_selection] = value
        else:
            print("Incorrect, please try again.")
            current_game()
            return
    elif rowselection == "9":
        if row9[actual_selection] == value:
            print("Correct!")
            startingrow9[actual_selection] = value
        else:
            print("Incorrect, please try again.")
            current_game()
            return
    else:
        print("Invalid input, please try again.")
        current_game()
        return
    print()
    if startingrow1 == row1 and startingrow2 == row2 and startingrow3 == row3 and startingrow4 == row4 and startingrow5 == row5 and startingrow6 == row6 and startingrow7 == row7 and startingrow8 == row8 and startingrow9 == row9:
        print("Congratulations, you have completed the game!")
        print("The final solution is:")
        print("A B C   D E F   G H I")
        print(' '.join(row1))
        print(' '.join(row2))
        print(' '.join(row3))
        print(' '.join(row4))
        print(' '.join(row5))
        print(' '.join(row6))
        print(' '.join(row7))
        print(' '.join(row8))
        print(' '.join(row9))
        quit()
    startingrow1.insert(3, "|")
    startingrow1.insert(7, "|")
    startingrow2.insert(3, "|")
    startingrow2.insert(7, "|")
    startingrow3.insert(3, "|")
    startingrow3.insert(7, "|")
    startingrow4.insert(3, "|")
    startingrow4.insert(7, "|")
    startingrow5.insert(3, "|")
    startingrow5.insert(7, "|")
    startingrow6.insert(3, "|")
    startingrow6.insert(7, "|")
    startingrow7.insert(3, "|")
    startingrow7.insert(7, "|")
    startingrow8.insert(3, "|")
    startingrow8.insert(7, "|")
    startingrow9.insert(3, "|")
    startingrow9.insert(7, "|")
    print("A B C   D E F   G H I")
    print(' '.join(startingrow1))
    print(' '.join(startingrow2))
    print(' '.join(startingrow3))
    print("─────────────────────")
    print(' '.join(startingrow4))
    print(' '.join(startingrow5))
    print(' '.join(startingrow6))
    print("─────────────────────")
    print(' '.join(startingrow7))
    print(' '.join(startingrow8))
    print(' '.join(startingrow9))

def Suduko():
    setup()
    starting_rows()
    for i in range(37):
        current_game()

Suduko()

