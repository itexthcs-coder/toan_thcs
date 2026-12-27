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

def bt_dang11_p4_b2_c6_ds6(self):
    # Dạng 11: So sánh phân số dương và phân số âm bằng phương pháp bắc cầu qua phân số trung gian
    while True:
        a = random.randint(12, 23)
        c = a + random.randint(4, 11)
        d = random.randint(31, 49)
        b = d + random.randint(5, 13)
        if math.gcd(a, b) == 1 and math.gcd(c, d) == 1 and math.gcd(a, d) == 1:
            break

    while True:
        a2 = random.randint(15, 29)
        c2 = a2 + random.randint(3, 9)
        d2 = random.randint(41, 61)
        b2 = d2 + random.randint(6, 15)
        if math.gcd(a2, b2) == 1 and math.gcd(c2, d2) == 1 and math.gcd(c2, b2) == 1:
            break

    noidungcauhoi = ('''Bằng cách chọn phân số trung gian thích hợp (không quy đồng mẫu số), hãy so sánh mỗi cặp phân số sau:
\\begin{enumEX}[a)]{1}
\\item $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$.
\\item $\\dfrac{-%s}{%s}$ và $\\dfrac{-%s}{%s}$.
\\end{enumEX}''' % (a, b, c, d, a2, b2, c2, d2))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Chọn phân số trung gian là $\\dfrac{%s}{%s}$:\\\\
- Vì hai phân số dương $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ có cùng tử số $%s > 0$ và $%s > %s$ nên $\\dfrac{%s}{%s} < \\dfrac{%s}{%s}$.\\\\
- Vì hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ có cùng mẫu số dương $%s$ và $%s < %s$ nên $\\dfrac{%s}{%s} < \\dfrac{%s}{%s}$.\\\\
Theo tính chất bắc cầu suy ra $\\dfrac{%s}{%s} < \\dfrac{%s}{%s} < \\dfrac{%s}{%s}$, vậy $\\dfrac{%s}{%s} < \\dfrac{%s}{%s}$.
\\item Trước hết so sánh hai phân số dương đối ứng $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ qua phân số trung gian $\\dfrac{%s}{%s}$:\\\\
- Vì $%s < %s$ nên $\\dfrac{%s}{%s} < \\dfrac{%s}{%s}$ (cùng mẫu dương $%s$).\\\\
- Vì $%s > %s$ nên $\\dfrac{%s}{%s} < \\dfrac{%s}{%s}$ (cùng tử dương $%s$).\\\\
Suy ra $\\dfrac{%s}{%s} < \\dfrac{%s}{%s}$.\\\\
Do đó khi đổi dấu âm, hai phân số âm đổi chiều bất đẳng thức:\\\\
$\\dfrac{-%s}{%s} > \\dfrac{-%s}{%s}$.
\\end{enumEX}''' % (
        a, d,
        a, b, a, d, a, b, d, a, b, a, d,
        a, d, c, d, d, a, c, a, d, c, d,
        a, b, a, d, c, d, a, b, c, d,
        a2, b2, c2, d2, c2, b2,
        a2, c2, a2, b2, c2, b2, b2,
        b2, d2, c2, b2, c2, d2, c2,
        a2, b2, c2, d2,
        a2, b2, c2, d2
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
