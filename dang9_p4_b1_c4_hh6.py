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

def bt_dang9_p4_b1_c4_hh6(self):
    combos = [
        (1, 1, 1),  # 60 + 90 + 120 = 270 -> thieu 90 (1 hinh vuong)
        (1, 2, 0),  # 60 + 180 = 240 -> thieu 120 (1 luc giac deu hoac 2 tam giac deu)
        (2, 2, 0),  # 120 + 180 = 300 -> thieu 60 (1 tam giac deu)
        (0, 2, 1),  # 180 + 120 = 300 -> thieu 60 (1 tam giac deu)
    ]
    m, n, p = random.choice(combos)
    tong = 60 * m + 90 * n + 120 * p
    thieu = 360 - tong
    if thieu == 90:
        goi_y = 'vừa khít để đặt thêm đúng $1$ hình vuông (có góc bằng $90^\\circ$)'
    elif thieu == 120:
        goi_y = 'vừa khít để đặt thêm $1$ hình lục giác đều (góc $120^\\circ$) hoặc $2$ hình tam giác đều ($2 \\cdot 60^\\circ = 120^\\circ$)'
    else:
        goi_y = 'vừa khít để đặt thêm đúng $1$ hình tam giác đều (có góc bằng $60^\\circ$)'

    parts = []
    terms = []
    if m > 0:
        parts.append('$%s$ hình tam giác đều' % m)
        terms.append('%s \\cdot 60^\\circ' % m)
    if n > 0:
        parts.append('$%s$ hình vuông' % n)
        terms.append('%s \\cdot 90^\\circ' % n)
    if p > 0:
        parts.append('$%s$ hình lục giác đều' % p)
        terms.append('%s \\cdot 120^\\circ' % p)
    mo_ta = ', '.join(parts)
    bieu_thuc = ' + '.join(terms)

    noidungcauhoi = (
        'Xét việc xếp khít các hình phẳng đều chung một đỉnh $O$ trên mặt phẳng mà không chồng lấn lên nhau.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Nếu chỉ dùng các hình tam giác đều giống nhau thì cần bao nhiêu hình để xếp kín $360^\\circ$ quanh đỉnh $O$? Hình tạo thành khi đó là hình gì?\n'
        '\\item Nếu chỉ dùng các hình vuông giống nhau thì cần bao nhiêu hình để xếp kín $360^\\circ$ quanh đỉnh $O$?\n'
        '\\item Tại đỉnh $O$, người ta xếp khít cạnh nhau %s. Tính số đo phần góc trống còn lại quanh $O$ và cho biết có thể chèn thêm hình phẳng đều nào trong bài học vào chỗ trống đó.\n'
        '\\end{enumEX}' % (mo_ta)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Mỗi góc của hình tam giác đều bằng $60^\\circ$. Số hình tam giác đều cần để xếp kín quanh đỉnh $O$ là: $360^\\circ : 60^\\circ = 6$ (hình). Khi xếp kín như vậy ta thu được một hình lục giác đều.\n'
        '\\item Mỗi góc của hình vuông bằng $90^\\circ$. Số hình vuông cần để xếp kín quanh đỉnh $O$ là: $360^\\circ : 90^\\circ = 4$ (hình).\n'
        '\\item Tổng số đo các góc đã xếp quanh đỉnh $O$ là: $%s = %s^\\circ$.\\\\\n'
        'Phần góc trống còn lại quanh đỉnh $O$ có số đo là: $360^\\circ - %s^\\circ = %s^\\circ$.\\\\\n'
        'Góc $%s^\\circ$ này %s.\n'
        '\\end{enumEX}' % (bieu_thuc, tong, tong, thieu, thieu, goi_y)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
