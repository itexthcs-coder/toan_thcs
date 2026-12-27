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

def bt_dang10_p4_b1_c6_ds6(self):
    # Dạng 10: Tìm số nguyên n để phân số chứa biến ở cả tử và mẫu (an + b)/(n + c) nhận giá trị nguyên
    a = random.choice([2, 3, 4])
    c = random.choice([1, 2, 3])
    r = random.choice([3, 5, 7])
    # Tu = a*(n + c) + r = a*n + (a*c + r)
    b = a * c + r
    divs = [-r, -1, 1, r]
    n_vals = [d - c for d in divs]
    f_vals = [a + (r // d) for d in divs]

    noidungcauhoi = (
        'Cho biểu thức $B = \\dfrac{%sn + %s}{n + %s}$ với $n$ là số nguyên và $n \\neq -%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy tách phần nguyên (biến đổi tử số theo mẫu số $n + %s$) để viết $B$ thành tổng của một số nguyên và một phân số có tử số không chứa $n$.\n'
        '\\item Tìm tất cả các số nguyên $n$ để $B$ nhận giá trị là một số nguyên.\n'
        '\\end{enumEX}'
        % (a, b, c, c, c)
    )

    divs_str = '; '.join(str(d) for d in divs)
    n_str = '; '.join(str(v) for v in n_vals)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Biến đổi tử số theo mẫu số $n + %s$:\\\\\n'
        '$%sn + %s = %s(n + %s) + %s$.\\\\\n'
        'Khi đó $B = \\dfrac{%s(n + %s) + %s}{n + %s} = %s + \\dfrac{%s}{n + %s}$.\n'
        '\\item Vì $%s \\in \\mathbb{Z}$ nên $B$ có giá trị nguyên khi và chỉ khi $\\dfrac{%s}{n + %s}$ có giá trị nguyên, tức $n + %s$ là ước nguyên của $%s$.\\\\\n'
        'Các ước nguyên của $%s$ là: $%s$.\\\\\n'
        'Lần lượt cho $n + %s$ bằng các giá trị trên, ta tìm được $n \\in \\{%s\\}$ (tất cả đều thỏa mãn $n \\neq -%s$).\\\\\n'
        'Khi đó các giá trị nguyên tương ứng của $B$ lần lượt là: $%s$.\n'
        '\\end{enumEX}'
        % (c, a, b, a, c, r, a, c, r, c, a, r, c, a, r, c, c, r, r, divs_str, c, n_str, c, '; '.join(str(v) for v in f_vals))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
