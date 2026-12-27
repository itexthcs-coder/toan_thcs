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

def bt_dang8_p4_b2_c6_ds6(self):
    # Dạng 8: Tìm tập các số nguyên x thỏa mãn bất đẳng thức phân số khác mẫu và lọc phân số tối giản
    while True:
        c = random.choice([4, 6, 8])
        k = random.choice([2, 3])
        M = c * k
        divs = [x for x in range(2, M) if M % x == 0 and x != c]
        b = random.choice(divs)
        e = random.choice(divs)
        if math.lcm(b, c, e) != M:
            continue
        a = random.randint(-b + 1, -1)
        d = random.randint(1, e + 1)
        if math.gcd(abs(a), b) != 1 or math.gcd(d, e) != 1:
            continue
        L = a * (M // b)
        R = d * (M // e)
        xs = [xv for xv in range(-25, 26) if L < k * xv < R]
        irreds = [xv for xv in xs if xv != 0 and math.gcd(abs(xv), c) == 1]
        if 4 <= len(xs) <= 8 and len(irreds) >= 2:
            break

    xs_str = '; '.join([str(xv) for xv in xs])
    irreds_str = '; '.join(['\\dfrac{%s}{%s}' % (xv, c) for xv in irreds])
    sum_xs = sum(xs)
    sum_expr = ' + '.join(['(%s)' % xv if xv < 0 else str(xv) for xv in xs])

    noidungcauhoi = ('''Cho điều kiện $\\dfrac{%s}{%s} < \\dfrac{x}{%s} < \\dfrac{%s}{%s}$ với $x$ là số nguyên.
\\begin{enumEX}[a)]{1}
\\item Quy đồng mẫu số để tìm tất cả các số nguyên $x$ thỏa mãn điều kiện đã cho và tính tổng các số nguyên đó.
\\item Trong các phân số $\\dfrac{x}{%s}$ lập được từ các giá trị $x$ vừa tìm, hãy liệt kê những phân số đã tối giản.
\\end{enumEX}''' % (a, b, c, d, e, c))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Mẫu số chung nhỏ nhất là $\\text{BCNN}(%s, %s, %s) = %s$.\\\\
Quy đồng mẫu chung $%s$:\\\\
$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$; $\\dfrac{x}{%s} = \\dfrac{%sx}{%s}$; $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Từ điều kiện đề bài suy ra $\\dfrac{%s}{%s} < \\dfrac{%sx}{%s} < \\dfrac{%s}{%s}$, tức là $%s < %sx < %s$.\\\\
Vì $x \\in \\mathbb{Z}$ nên thử chọn ta tìm được $x \\in \\{%s\\}$.\\\\
Tổng tất cả các giá trị nguyên $x$ tìm được là: $%s = %s$.
\\item Thay lần lượt các giá trị $x$ vào $\\dfrac{x}{%s}$ và kiểm tra ước chung lớn nhất của $|x|$ và $%s$ bằng $1$, các phân số tối giản là:\\\\
$%s$.
\\end{enumEX}''' % (
        b, c, e, M, M,
        a, b, L, M, c, k, M, d, e, R, M,
        L, M, k, M, R, M, L, k, R,
        xs_str, sum_expr, sum_xs,
        c, c, irreds_str
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
