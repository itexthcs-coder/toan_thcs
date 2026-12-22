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

def bt_dang3_p4_b1_c4_hh6(self):
    ten = random.choice(['ABC', 'MNP', 'DEF'])
    d1, d2, d3 = ten[0], ten[1], ten[2]
    a = random.randint(3, 8)
    cv = 3 * a

    noidungcauhoi = (
        'Bằng thước thẳng và ê ke có góc $60^\\circ$, hãy thực hiện các yêu cầu sau:\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trình bày chi tiết các bước vẽ tam giác đều $%s$ có cạnh bằng $%s\\text{ cm}$.\n'
        '\\item Sau khi vẽ xong, em cần kiểm tra những yếu tố nào để khẳng định tam giác $%s$ vừa vẽ đúng là tam giác đều cạnh $%s\\text{ cm}$?\n'
        '\\item Tính tổng số đo ba góc và chu vi của tam giác đều $%s$.\n'
        '\\end{enumEX}' % (ten, a, ten, a, ten)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Các bước vẽ tam giác đều $%s$ cạnh $%s\\text{ cm}$ như sau:\\\\\n'
        '- \\textit{Bước 1:} Dùng thước thẳng vẽ đoạn thẳng $%s%s = %s\\text{ cm}$.\\\\\n'
        '- \\textit{Bước 2:} Dùng ê ke có góc $60^\\circ$ vẽ góc $\\widehat{%s%sx} = 60^\\circ$.\\\\\n'
        '- \\textit{Bước 3:} Tương tự (nằm cùng phía đối với $%s%s$), dùng ê ke có góc $60^\\circ$ vẽ góc $\\widehat{%s%sy} = 60^\\circ$. Hai tia $%sx$ và $%sy$ cắt nhau tại $%s$, ta được tam giác đều $%s$.\n'
        '\\item Để kiểm tra lại hình vừa vẽ, ta thực hiện:\\\\\n'
        '- Dùng thước thẳng đo lại xem ba cạnh $%s%s, %s%s, %s%s$ có cùng bằng $%s\\text{ cm}$ không.\\\\\n'
        '- Dùng thước đo góc kiểm tra xem ba góc $\\widehat{%s}, \\widehat{%s}, \\widehat{%s}$ có cùng bằng $60^\\circ$ không.\n'
        '\\item Tổng số đo ba góc của tam giác đều $%s$ là: $3 \\cdot 60^\\circ = 180^\\circ$.\\\\\n'
        'Chu vi của tam giác đều $%s$ là: $3 \\cdot %s = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}' % (ten, a, d1, d2, a, d2, d1, d1, d2, d1, d2, d1, d2, d3, ten, d1, d2, d2, d3, d3, d1, a, d1, d2, d3, ten, ten, a, cv)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
