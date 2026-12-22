# -*- coding: utf-8 -*-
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
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang4_p4_b1_c4_hh6(self):
    ten = random.choice(['ABCD', 'MNPQ', 'EFGH'])
    d1, d2, d3, d4 = ten[0], ten[1], ten[2], ten[3]
    a = random.randint(3, 9)
    cv = 4 * a
    dt = a * a

    noidungcauhoi = (
        'Cho độ dài đoạn thẳng bằng $%s\\text{ cm}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trình bày chi tiết $4$ bước vẽ hình vuông $%s$ có cạnh $%s\\text{ cm}$ bằng thước thẳng và ê ke.\n'
        '\\item Giải thích vì sao hai điểm $%s$ và $%s$ phải lấy nằm cùng một phía đối với đường thẳng $%s%s$.\n'
        '\\item Tính chu vi và diện tích của hình vuông $%s$ vừa vẽ.\n'
        '\\end{enumEX}' % (a, ten, a, d4, d3, d1, d2, ten)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Các bước vẽ hình vuông $%s$ cạnh $%s\\text{ cm}$:\\\\\n'
        '- \\textit{Bước 1:} Dùng thước thẳng vẽ đoạn thẳng $%s%s = %s\\text{ cm}$.\\\\\n'
        '- \\textit{Bước 2:} Dùng ê ke vẽ đường thẳng vuông góc với $%s%s$ tại $%s$, trên đường thẳng đó xác định điểm $%s$ sao cho $%s%s = %s\\text{ cm}$.\\\\\n'
        '- \\textit{Bước 3:} Dùng ê ke vẽ đường thẳng vuông góc với $%s%s$ tại $%s$, trên đường thẳng đó xác định điểm $%s$ (nằm cùng phía với $%s$ đối với đường thẳng $%s%s$) sao cho $%s%s = %s\\text{ cm}$.\\\\\n'
        '- \\textit{Bước 4:} Dùng thước thẳng nối $%s$ với $%s$, ta thu được hình vuông $%s$.\n'
        '\\item Hai điểm $%s$ và $%s$ phải nằm cùng một phía đối với đường thẳng $%s%s$ để khi nối $%s%s$ thì đoạn $%s%s$ không cắt $%s%s$, tạo thành bốn cạnh khép kín với $%s%s = %s\\text{ cm}$ và bốn góc đều bằng $90^\\circ$.\n'
        '\\item Chu vi hình vuông $%s$ là: $4 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Diện tích hình vuông $%s$ là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}' % (ten, a, d1, d2, a, d1, d2, d1, d4, d1, d4, a, d1, d2, d2, d3, d4, d1, d2, d2, d3, a, d3, d4, ten, d4, d3, d1, d2, d3, d4, d3, d4, d1, d2, d3, d4, a, ten, a, cv, ten, a, a, dt)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
