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

def bt_dang4_p4_b3_c6_ds6(self):
    # Dạng 4: Tính hợp lý hai biểu thức phân số dùng giao hoán, kết hợp, số đối và cộng với 0
    b1, b2 = random.sample([5, 7, 9, 11], 2)
    a1 = random.choice([i for i in range(-b1 + 1, 0) if math.gcd(abs(i), b1) == 1])
    a3 = -a1
    a2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
    a4 = random.choice([i for i in range(-2 * b2, -1) if math.gcd(abs(i), b2) == 1])
    g2 = Fraction(a2 + a4, b2)
    while g2 == 0 or g2.denominator == 1:
        a4 = random.choice([i for i in range(-2 * b2, -1) if math.gcd(abs(i), b2) == 1])
        g2 = Fraction(a2 + a4, b2)

    c1, c2 = random.sample([4, 6, 8, 9, 10], 2)
    p1 = random.choice([i for i in range(1, c1) if math.gcd(i, c1) == 1])
    p3 = c1 - p1  # tong = 1
    p2 = random.choice([i for i in range(-c2 + 1, 0) if math.gcd(abs(i), c2) == 1])
    p4 = -c2 - p2  # tong = -1
    p5_b = random.choice([5, 7, 11])
    p5_a = random.choice([i for i in range(-p5_b + 1, p5_b) if i != 0 and math.gcd(abs(i), p5_b) == 1])

    noidungcauhoi = ('''Tính giá trị các biểu thức sau một cách hợp lý (nêu rõ tính chất đã sử dụng):
\\begin{enumEX}[a)]{1}
\\item $A = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} + \\dfrac{%s}{%s} + \\dfrac{%s}{%s}$.
\\item $B = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} + \\dfrac{%s}{%s} + \\dfrac{%s}{%s} + \\dfrac{%s}{%s}$.
\\end{enumEX}''' % (a1, b1, a2, b2, a3, b1, a4, b2, p1, c1, p2, c2, p5_a, p5_b, p3, c1, p4, c2))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Áp dụng tính chất giao hoán và kết hợp của phép cộng phân số:\\\\
$A = \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right) + \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right)$\\\\
$= 0 + \\left(\\dfrac{%s}{%s}\\right) = \\dfrac{%s}{%s}$ (cộng với số $0$).
\\item Áp dụng tính chất giao hoán và kết hợp:\\\\
$B = \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right) + \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right) + \\dfrac{%s}{%s}$\\\\
$= \\dfrac{%s}{%s} + \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = 1 + (-1) + \\dfrac{%s}{%s}$\\\\
$= 0 + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.
\\end{enumEX}''' % (
        a1, b1, a3, b1, a2, b2, a4, b2, g2.numerator, g2.denominator, g2.numerator, g2.denominator,
        p1, c1, p3, c1, p2, c2, p4, c2, p5_a, p5_b,
        c1, c1, -c2, c2, p5_a, p5_b, p5_a, p5_b, p5_a, p5_b, p5_a, p5_b
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
