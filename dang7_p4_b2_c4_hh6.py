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

def bt_dang7_p4_b2_c4_hh6(self):
    # Chon b, k -> cv_hcn = 2*(k+1)*b; chon b chan de chia het cho 4 -> cv_hcn = 4*c_thoi!
    b = random.choice([4, 6, 8, 10])
    k = random.choice([2, 3, 4])
    a = k * b
    cv = 2 * (a + b)
    c_thoi = cv // 4
    dt_hcn = a * b
    d1 = b - 1
    d2 = a + 3
    canh_ben = (cv - d1 - d2) // 2

    noidungcauhoi = (
        'Cho một hình thoi có cạnh bằng $%s\\text{ cm}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Một hình chữ nhật có chu vi bằng chu vi hình thoi nói trên và có chiều dài gấp $%s$ lần chiều rộng. Tính chiều dài, chiều rộng và diện tích của hình chữ nhật đó.\n'
        '\\item Một hình thang cân cũng có chu vi bằng chu vi hình thoi đó, biết hai cạnh đáy của hình thang cân dài $%s\\text{ cm}$ và $%s\\text{ cm}$. Tính độ dài mỗi cạnh bên của hình thang cân đó.\n'
        '\\end{enumEX}' % (c_thoi, k, d1, d2)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chu vi hình thoi (cũng là chu vi hình chữ nhật) bằng: $4 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Nửa chu vi hình chữ nhật là: $%s : 2 = %s\\text{ (cm)}$.\\\\\n'
        'Vì chiều dài gấp $%s$ lần chiều rộng nên tổng số phần bằng nhau là $%s + 1 = %s$ (phần).\\\\\n'
        'Chiều rộng hình chữ nhật là: $%s : %s = %s\\text{ (cm)}$.\\\\\n'
        'Chiều dài hình chữ nhật là: $%s \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Diện tích hình chữ nhật là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Tổng độ dài hai cạnh bên của hình thang cân là: $%s - (%s + %s) = %s\\text{ (cm)}$.\\\\\n'
        'Vì hai cạnh bên của hình thang cân bằng nhau nên độ dài mỗi cạnh bên là: $%s : 2 = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}' % (
            c_thoi, cv, cv, a + b, k, k, k + 1,
            a + b, k + 1, b, k, b, a, a, b, dt_hcn,
            cv, d1, d2, 2 * canh_ben, 2 * canh_ben, canh_ben
        )
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
