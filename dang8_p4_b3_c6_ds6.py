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

def bt_dang8_p4_b3_c6_ds6(self):
    # Dạng 8: Tìm số nguyên x ở tử và mẫu kết hợp quy tắc cộng trừ phân số với bằng nhau của hai phân số
    while True:
        b, d = random.sample([3, 4, 5, 6, 8], 2)
        a = random.choice([i for i in range(-b + 1, b) if i != 0 and math.gcd(abs(i), b) == 1])
        c = random.choice([i for i in range(-d + 1, d) if i != 0 and math.gcd(abs(i), d) == 1])
        rhs_a = Fraction(c, d) - Fraction(a, b)
        if rhs_a == 0 or rhs_a.denominator == 1:
            continue
        t1 = random.choice([2, 3])
        m1 = rhs_a.denominator * t1
        k1 = random.choice([i for i in range(-9, 10) if i != 0])
        x_a = k1 + rhs_a.numerator * t1

        q, v = random.sample([3, 4, 5, 6], 2)
        p = random.choice([i for i in range(1, q) if math.gcd(i, q) == 1])
        u = random.choice([i for i in range(-v + 1, v) if i != 0 and math.gcd(abs(i), v) == 1])
        diff_b = Fraction(p, q) - Fraction(u, v)
        if diff_b == 0 or diff_b.denominator == 1:
            continue
        t2 = random.choice([2, 3, -2])
        r = diff_b.numerator * t2
        s_den = random.choice([-4, -3, 2, 3, 5])
        x_b = diff_b.denominator * t2 - s_den
        if x_b + s_den != 0 and -50 <= x_a <= 50 and -50 <= x_b <= 50:
            break

    lhs1 = 'x - %s' % k1 if k1 > 0 else 'x + %s' % (-k1)
    den2 = 'x + %s' % s_den if s_den > 0 else 'x - %s' % (-s_den)

    noidungcauhoi = ('''Tìm các số nguyên $x$ thỏa mãn mỗi đẳng thức sau:
\\begin{enumEX}[a)]{1}
\\item $\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.
\\item $\\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (với $%s \\neq 0$).
\\end{enumEX}''' % (lhs1, m1, a, b, c, d, p, q, r, den2, u, v, den2))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Chuyển vế ta có $\\dfrac{%s}{%s} = \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Áp dụng quy tắc bằng nhau: $(%s) \\cdot %s = %s \\cdot %s \\Rightarrow %s = %s \\Rightarrow x = %s$.
\\item Chuyển vế ta có $\\dfrac{%s}{%s} = \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Áp dụng quy tắc bằng nhau: $%s \\cdot (%s) = %s \\cdot %s \\Rightarrow %s = %s \\Rightarrow x = %s$.
\\end{enumEX}''' % (
        lhs1, m1, c, d, a, b, rhs_a.numerator, rhs_a.denominator,
        lhs1, rhs_a.denominator, rhs_a.numerator, m1, lhs1, rhs_a.numerator * t1, x_a,
        r, den2, p, q, u, v, diff_b.numerator, diff_b.denominator,
        diff_b.numerator, den2, r, diff_b.denominator, den2, diff_b.denominator * t2, x_b
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
