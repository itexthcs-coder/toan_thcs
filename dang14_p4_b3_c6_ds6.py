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

def bt_dang14_p4_b3_c6_ds6(self):
    # Dạng 14: Chứng minh giá trị biểu thức phân số chứa x không phụ thuộc vào phân số x và so sánh với 1
    while True:
        b, d = random.sample([3, 4, 5, 6, 8], 2)
        a = random.choice([i for i in range(1, b) if math.gcd(i, b) == 1])
        c = random.choice([i for i in range(1, d) if math.gcd(i, d) == 1])
        e = random.choice([i for i in range(-b + 1, b) if i != 0 and math.gcd(abs(i), b) == 1])
        val = Fraction(a, b) + Fraction(c, d) - Fraction(e, b)
        if val > 0 and val != 1 and val.denominator > 1:
            break

    f_bd = Fraction(a - e, b)
    comp_w = 'lớn hơn $1$' if val > 1 else 'nhỏ hơn $1$'
    sym_w = '>' if val > 1 else '<'

    noidungcauhoi = ('''Cho biểu thức $E = \\left(\\dfrac{%s}{%s} + x\\right) - \\left(x - \\dfrac{%s}{%s}\\right) - \\dfrac{%s}{%s}$ với $x$ là một phân số bất kì.
\\begin{enumEX}[a)]{1}
\\item Hãy chứng minh rằng giá trị của biểu thức $E$ không phụ thuộc vào $x$.
\\item Tính giá trị của $E$ (dưới dạng phân số tối giản) và cho biết $E$ lớn hơn hay nhỏ hơn $1$.
\\end{enumEX}''' % (a, b, c, d, e, b))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Áp dụng quy tắc bỏ dấu ngoặc và tính chất giao hoán, kết hợp:\\\\
$E = \\dfrac{%s}{%s} + x - x + \\dfrac{%s}{%s} - \\dfrac{%s}{%s}$\\\\
$= (x - x) + \\left(\\dfrac{%s}{%s} - \\dfrac{%s}{%s}\\right) + \\dfrac{%s}{%s}$\\\\
$= 0 + \\left(\\dfrac{%s}{%s} - \\dfrac{%s}{%s}\\right) + \\dfrac{%s}{%s}$.\\\\
Vì $x + (-x) = 0$ nên kết quả thu gọn của $E$ không còn chứa $x$, chứng tỏ giá trị của $E$ không phụ thuộc vào $x$.
\\item Tính tiếp giá trị của $E$:\\\\
$E = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Vì $%s %s %s$ nên $E$ %s (cụ thể $\\dfrac{%s}{%s} %s 1$).
\\end{enumEX}''' % (
        a, b, c, d, e, b,
        a, b, e, b, c, d,
        a, b, e, b, c, d,
        f_bd.numerator, f_bd.denominator, c, d, val.numerator, val.denominator,
        val.numerator, sym_w, val.denominator, comp_w, val.numerator, val.denominator, sym_w
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
