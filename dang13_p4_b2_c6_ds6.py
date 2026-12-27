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

def bt_dang13_p4_b2_c6_ds6(self):
    # Dạng 13: Kết hợp đổi hỗn số và quy tắc bằng nhau để tìm x, y rồi so sánh
    b = random.choice([3, 4, 5, 6])
    r = random.choice([i for i in range(1, b) if math.gcd(i, b) == 1])
    q = random.randint(1, 4)
    num_h = q * b + r
    t1 = random.randint(2, 4)
    m = t1 * b
    k = random.choice([i for i in range(-12, 13) if i != 0])
    x_val = k + t1 * num_h

    # Phan b: -num_h / b = y / (-b * t2)
    t2 = random.randint(2, 5)
    while t2 == t1:
        t2 = random.randint(2, 5)
    m2 = -b * t2
    y_val = num_h * t2

    lhs_str = 'x - %s' % k if k > 0 else 'x + %s' % (-k)
    fx = Fraction(x_val, m)
    fy = Fraction(y_val, abs(m2))
    mc_cmp = math.lcm(fx.denominator, fy.denominator)
    nx_c, ny_c = fx.numerator * (mc_cmp // fx.denominator), fy.numerator * (mc_cmp // fy.denominator)
    sym_xy = '>' if fx > fy else ('<' if fx < fy else '=')

    noidungcauhoi = ('''Tìm các số nguyên $x, y$ thỏa mãn các đẳng thức sau rồi thực hiện so sánh:
\\begin{enumEX}[a)]{1}
\\item Tìm số nguyên $x$ biết $\\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}$.
\\item Tìm số nguyên $y$ biết $\\dfrac{y}{%s} = -%s\\dfrac{%s}{%s}$, sau đó so sánh hai phân số $\\dfrac{x}{%s}$ và $\\dfrac{y}{%s}$.
\\end{enumEX}''' % (lhs_str, m, q, r, b, m2, q, r, b, m, abs(m2)))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đổi hỗn số dương sang phân số: $%s\\dfrac{%s}{%s} = \\dfrac{%s \\cdot %s + %s}{%s} = \\dfrac{%s}{%s}$.\\\\
Theo đề bài ta có $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Áp dụng quy tắc bằng nhau của hai phân số: $(%s) \\cdot %s = %s \\cdot %s \\Rightarrow %s = %s \\Rightarrow x = %s %s %s = %s$.
\\item Ta có $-%s\\dfrac{%s}{%s} = \\dfrac{-%s}{%s}$, nên $\\dfrac{y}{%s} = \\dfrac{-%s}{%s}$.\\\\
Suy ra $y \\cdot %s = (%s) \\cdot (%s) = %s \\Rightarrow y = \\dfrac{%s}{%s} = %s$.\\\\
Ta cần so sánh hai phân số $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Quy đồng về mẫu chung $%s$: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Vì $%s %s %s$ nên $\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$.
\\end{enumEX}''' % (
        q, r, b, q, b, r, b, num_h, b,
        lhs_str, m, num_h, b,
        lhs_str, b, num_h, m, lhs_str, t1 * num_h, t1 * num_h, '+' if k > 0 else '-', abs(k), x_val,
        q, r, b, num_h, b, m2, -num_h, b,
        b, -num_h, m2, num_h * (-m2), num_h * (-m2), b, y_val,
        x_val, m, fx.numerator, fx.denominator, y_val, abs(m2), fy.numerator, fy.denominator,
        mc_cmp, fx.numerator, fx.denominator, nx_c, mc_cmp, fy.numerator, fy.denominator, ny_c, mc_cmp,
        nx_c, sym_xy, ny_c, x_val, m, sym_xy, y_val, abs(m2)
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
