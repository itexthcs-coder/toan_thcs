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

def bt_dang11_p4_b3_c6_ds6(self):
    # Dạng 11: Tìm các số nguyên x thỏa mãn a/b - c/d < x < e/f + g/h và lọc phân số tối giản x/M
    while True:
        b, d = random.sample([3, 4, 5, 6], 2)
        f, h = random.sample([3, 4, 5, 6], 2)
        a = random.choice([i for i in range(-b + 1, 0) if math.gcd(abs(i), b) == 1])
        c = random.choice([i for i in range(1, d) if math.gcd(i, d) == 1])
        e = random.choice([i for i in range(1, 2 * f) if math.gcd(i, f) == 1])
        g = random.choice([i for i in range(1, h) if math.gcd(i, h) == 1])
        low_f = Fraction(a, b) - Fraction(c, d)
        high_f = Fraction(e, f) + Fraction(g, h)
        xs = [xv for xv in range(-10, 11) if low_f < xv < high_f]
        M_den = random.choice([4, 6])
        irreds = [xv for xv in xs if xv != 0 and math.gcd(abs(xv), M_den) == 1]
        if low_f.denominator > 1 and high_f.denominator > 1 and 3 <= len(xs) <= 5 and len(irreds) >= 2:
            break

    xs_str = '; '.join([str(xv) for xv in xs])
    sum_xs = sum(xs)
    sum_expr = ' + '.join(['(%s)' % xv if xv < 0 else str(xv) for xv in xs])
    irreds_str = '; '.join(['\\dfrac{%s}{%s}' % (xv, M_den) for xv in irreds])

    noidungcauhoi = ('''Cho điều kiện $\\dfrac{%s}{%s} - \\dfrac{%s}{%s} < x < \\dfrac{%s}{%s} + \\dfrac{%s}{%s}$ với $x \\in \\mathbb{Z}$.
\\begin{enumEX}[a)]{1}
\\item Tìm tất cả các số nguyên $x$ thỏa mãn điều kiện trên và tính tổng của chúng.
\\item Trong các phân số $\\dfrac{x}{%s}$ lập được từ các giá trị $x$ vừa tìm, hãy viết các phân số tối giản rồi tính tổng của các phân số tối giản đó.
\\end{enumEX}''' % (a, b, c, d, e, f, g, h, M_den))

    sum_irred = sum([Fraction(xv, M_den) for xv in irreds])
    sum_irred_s = str(sum_irred.numerator) if sum_irred.denominator == 1 else '\\dfrac{%s}{%s}' % (sum_irred.numerator, sum_irred.denominator)

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Tính hai vế của bất đẳng thức kép:\\\\
- Vế trái: $\\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
- Vế phải: $\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Khi đó $\\dfrac{%s}{%s} < x < \\dfrac{%s}{%s}$, với $x \\in \\mathbb{Z}$ suy ra $x \\in \\{%s\\}$.\\\\
Tổng các số nguyên $x$ là: $%s = %s$.
\\item Trong các số $x$ tìm được, những giá trị có $\\text{ƯCLN}(|x|, %s) = 1$ tạo thành các phân số tối giản là: $%s$.\\\\
Tổng các phân số tối giản đó bằng: $%s$.
\\end{enumEX}''' % (
        a, b, c, d, low_f.numerator, low_f.denominator,
        e, f, g, h, high_f.numerator, high_f.denominator,
        low_f.numerator, low_f.denominator, high_f.numerator, high_f.denominator, xs_str,
        sum_expr, sum_xs,
        M_den, irreds_str, sum_irred_s
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
