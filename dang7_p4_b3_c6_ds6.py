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

def bt_dang7_p4_b3_c6_ds6(self):
    # Dạng 7: Tìm phân số x trong phương trình cộng trừ nhiều số hạng và phương trình chứa dấu ngoặc
    while True:
        b, d, f = random.sample([3, 4, 5, 6, 8], 3)
        a = random.choice([i for i in range(-b + 1, b) if i != 0 and math.gcd(abs(i), b) == 1])
        c = random.choice([i for i in range(1, d) if math.gcd(i, d) == 1])
        e = random.choice([i for i in range(1, f) if math.gcd(i, f) == 1])
        rhs_a = Fraction(c, d) - Fraction(e, f)
        x_a = rhs_a - Fraction(a, b)

        p, q = random.choice([1, 2, 3]), random.choice([4, 5])
        while math.gcd(p, q) != 1:
            p = 1
        r, s = random.choice([1, 2]), random.choice([3, 6])
        while math.gcd(r, s) != 1:
            r = 1
        u, v = random.choice([-1, 1]), random.choice([4, 5])
        # p/q - (x - r/s) = u/v => x - r/s = p/q - u/v => x = p/q - u/v + r/s
        in_par = Fraction(p, q) - Fraction(u, v)
        x_b = in_par + Fraction(r, s)
        if x_a != 0 and x_a.denominator > 1 and rhs_a.denominator > 1 and x_b != 0 and x_b.denominator > 1:
            break

    noidungcauhoi = ('''Tìm phân số $x$ (viết dưới dạng phân số tối giản có mẫu dương) biết:
\\begin{enumEX}[a)]{1}
\\item $x + \\dfrac{%s}{%s} = \\dfrac{%s}{%s} - \\dfrac{%s}{%s}$.
\\item $\\dfrac{%s}{%s} - \\left(x - \\dfrac{%s}{%s}\\right) = \\dfrac{%s}{%s}$.
\\end{enumEX}''' % (a, b, c, d, e, f, p, q, r, s, u, v))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Tính vế phải: $\\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Khi đó $x + \\dfrac{%s}{%s} = \\dfrac{%s}{%s} \\Rightarrow x = \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.
\\item Ta có $x - \\dfrac{%s}{%s} = \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Suy ra $x = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.
\\end{enumEX}''' % (
        c, d, e, f, rhs_a.numerator, rhs_a.denominator,
        a, b, rhs_a.numerator, rhs_a.denominator, rhs_a.numerator, rhs_a.denominator, a, b, x_a.numerator, x_a.denominator,
        r, s, p, q, u, v, in_par.numerator, in_par.denominator,
        in_par.numerator, in_par.denominator, r, s, x_b.numerator, x_b.denominator
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
