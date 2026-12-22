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

def bt_dang6_p4_b1_c4_hh6(self):
    c_hv = random.randint(4, 14)
    d = random.randint(2, 6)
    c_lg = c_hv + d
    tong_cv = 4 * c_hv + 6 * c_lg
    bu = 6 * d
    tong_10 = tong_cv - bu

    noidungcauhoi = (
        'Một hình lục giác đều và một hình vuông có tổng chu vi bằng $%s\\text{ cm}$. Biết rằng mỗi cạnh của hình lục giác đều dài hơn mỗi cạnh của hình vuông là $%s\\text{ cm}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm độ dài cạnh của hình vuông và độ dài cạnh của hình lục giác đều.\n'
        '\\item Tính chu vi mỗi hình và diện tích của hình vuông đó.\n'
        '\\end{enumEX}' % (tong_cv, d)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì mỗi cạnh hình lục giác đều dài hơn cạnh hình vuông là $%s\\text{ cm}$ nên $6$ cạnh của hình lục giác đều dài hơn $6$ lần cạnh hình vuông là: $6 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Nếu bớt mỗi cạnh hình lục giác đều đi $%s\\text{ cm}$ thì cả $6$ cạnh lục giác đều và $4$ cạnh hình vuông đều bằng cạnh hình vuông, khi đó tổng độ dài $10$ cạnh bằng nhau là:\\\\\n'
        '$%s - %s = %s\\text{ (cm)}$.\\\\\n'
        'Độ dài cạnh của hình vuông là: $%s : (4 + 6) = %s\\text{ (cm)}$.\\\\\n'
        'Độ dài cạnh của hình lục giác đều là: $%s + %s = %s\\text{ (cm)}$.\n'
        '\\item Chu vi hình vuông là: $4 \\cdot %s = %s\\text{ (cm)}$; diện tích hình vuông là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Chu vi hình lục giác đều là: $6 \\cdot %s = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}' % (d, d, bu, d, tong_cv, bu, tong_10, tong_10, c_hv, c_hv, d, c_lg, c_hv, 4 * c_hv, c_hv, c_hv, c_hv * c_hv, c_lg, 6 * c_lg)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
