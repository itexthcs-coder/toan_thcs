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

def bt_dang9_p4_b1_c6_ds6(self):
    # Dạng 9: Tìm tất cả các số nguyên n để k/(n + m) nhận giá trị nguyên và lập bảng
    k = random.choice([4, 6, 8, 9])
    m = random.choice([-4, -3, -2, 2, 3, 4])
    divs = [i for i in range(-k, k + 1) if i != 0 and k % i == 0]
    n_vals = [d - m for d in divs]
    a_vals = [k // d for d in divs]

    if m > 0:
        den_str = 'n + %s' % m
    else:
        den_str = 'n - %s' % (-m)

    noidungcauhoi = (
        'Cho phân số $M = \\dfrac{%s}{%s}$ với $n$ là số nguyên và $%s \\neq 0$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm tất cả các giá trị nguyên của $n$ để phân số $M$ nhận giá trị là một số nguyên.\n'
        '\\item Lập bảng đối chiếu từng giá trị của $n$ tìm được với giá trị tương ứng của $M$ và chỉ ra giá trị lớn nhất của $M$.\n'
        '\\end{enumEX}'
        % (k, den_str, den_str)
    )

    divs_str = '; '.join(str(d) for d in divs)
    n_str = '; '.join(str(v) for v in n_vals)
    cols_spec = '|c|' + 'c|' * len(divs)
    row_d = ' & '.join('$%s$' % d for d in divs)
    row_n = ' & '.join('$%s$' % nv for nv in n_vals)
    row_m = ' & '.join('$%s$' % av for av in a_vals)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Phân số $M = \\dfrac{%s}{%s}$ có giá trị nguyên khi và chỉ khi $%s$ chia hết cho $%s$, hay $%s$ là ước nguyên của $%s$.\\\\\n'
        'Tập hợp các ước nguyên của $%s$ là: $\\{%s\\}$.\\\\\n'
        'Giải từng trường hợp cho $%s$ bằng các ước trên, ta tìm được $n \\in \\{%s\\}$.\n'
        '\\item Bảng giá trị của $n$ và $M$ tương ứng:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{%s}\n'
        '\\hline\n'
        '$%s$ & %s \\\\\n'
        '\\hline\n'
        '$n$ & %s \\\\\n'
        '\\hline\n'
        '$M$ & %s \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Giá trị lớn nhất của $M$ là $%s$ (đạt được khi $n = %s$).\n'
        '\\end{enumEX}'
        % (k, den_str, k, den_str, den_str, k, k, divs_str, den_str, n_str, cols_spec, den_str, row_d, row_n, row_m, k, 1 - m)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
