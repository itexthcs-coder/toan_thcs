# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP


def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

ROMAN_30 = {
    1: 'I', 2: 'II', 3: 'III', 4: 'IV', 5: 'V',
    6: 'VI', 7: 'VII', 8: 'VIII', 9: 'IX', 10: 'X',
    11: 'XI', 12: 'XII', 13: 'XIII', 14: 'XIV', 15: 'XV',
    16: 'XVI', 17: 'XVII', 18: 'XVIII', 19: 'XIX', 20: 'XX',
    21: 'XXI', 22: 'XXII', 23: 'XXIII', 24: 'XXIV', 25: 'XXV',
    26: 'XXVI', 27: 'XXVII', 28: 'XXVIII', 29: 'XXIX', 30: 'XXX',
}

def bt_dang1_p4_b2_c1_ds6(self):
    # Chọn 2 số tiêu biểu (6-9 chữ số) có đọc chuẩn xác tiếng Việt
    configs = [
        (
            '27\\,501', 'hai mươi bảy nghìn năm trăm linh một', 7, 'nghìn', '7\\,000',
            '4\\,015\\,308', 'bốn triệu không trăm mười lăm nghìn ba trăm linh tám', 4, 'triệu', '4\\,000\\,000'
        ),
        (
            '106\\,712', 'một trăm linh sáu nghìn bảy trăm mười hai', 6, 'nghìn', '6\\,000',
            '7\\,110\\,385', 'bảy triệu một trăm mười nghìn ba trăm tám mươi lăm', 7, 'triệu', '7\\,000\\,000'
        ),
        (
            '35\\,409', 'ba mươi lăm nghìn bốn trăm linh chín', 5, 'nghìn', '5\\,000',
            '8\\,204\\,017', 'tám triệu hai trăm linh bốn nghìn không trăm mười bảy', 2, 'trăm nghìn', '200\\,000'
        ),
    ]
    n1, read1, d1, h1, val1, n2, read2, d2, h2, val2 = random.choice(configs)

    noidungcauhoi = (
        """Cho hai số tự nhiên viết trong hệ thập phân là $%s$ và $%s$.
\\begin{enumEX}[a)]{1}
\\item Đọc mỗi số đã cho.
\\item Cho biết chữ số $%s$ trong số thứ nhất và chữ số $%s$ trong số thứ hai lần lượt đứng ở hàng nào và có giá trị là bao nhiêu?
\\end{enumEX}"""
        % (n1, n2, str(d1), str(d2))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Cách đọc hai số đã cho:
\\begin{itemize}
\\item Số $%s$ đọc là: %s.
\\item Số $%s$ đọc là: %s.
\\end{itemize}
\\item Xác định hàng và giá trị từng chữ số:
\\begin{itemize}
\\item Trong số $%s$, chữ số $%s$ đứng ở hàng %s nên có giá trị bằng $%s$.
\\item Trong số $%s$, chữ số $%s$ đứng ở hàng %s nên có giá trị bằng $%s$.
\\end{itemize}
\\end{enumEX}"""
        % (n1, read1, n2, read2, n1, str(d1), h1, val1, n2, str(d2), h2, val2)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
