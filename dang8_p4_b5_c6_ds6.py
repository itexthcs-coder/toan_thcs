# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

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

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

def _fmt_mixed(f):
    f = Fraction(f)
    q = f.numerator // f.denominator
    r = f.numerator % f.denominator
    if r == 0:
        return str(q)
    return '%s\\dfrac{%s}{%s}' % (q, r, f.denominator)

def bt_dang8_p4_b5_c6_ds6(self):
    # Dạng 8: Giải phương trình tìm x dạng m/n*(x - a/b) = c/d và bài toán tăng/giảm thêm hằng số
    while True:
        fm = Fraction(random.choice([2, 3, 4]), random.choice([3, 5, 7]))
        fa = Fraction(random.choice([1, 2, 3]), random.choice([2, 4, 5]))
        fc = Fraction(random.choice([-3, -2, 2, 3]), random.choice([4, 5, 7]))
        xA = fc / fm + fa

        n2 = random.choice([3, 4, 5, 7])
        m2 = random.choice([i for i in range(1, n2) if math.gcd(i, n2) == 1])
        c2 = Fraction(n2 + m2, n2)
        xB = n2 * random.choice([4, 5, 6, 8])
        k_sub = random.choice([5, 7, 9, 12])
        d_res = int(xB * c2) - k_sub
        if fm.denominator > 1 and fa.denominator > 1 and fc.denominator > 1 and xA.denominator > 1 and d_res > 0:
            break

    noidungcauhoi = ('''Tìm $x$ trong mỗi bài toán sau:
\\begin{enumEX}[a)]{1}
\\item $%s$ của $\\left(x - %s\\right)$ bằng $%s$.
\\item Một số $x$ sau khi tăng thêm $%s$ của chính số đó rồi bớt đi $%s$ thì được kết quả bằng $%s$.
\\end{enumEX}''' % (
        fmt_num(fm), fmt_num(fa), fmt_num(fc),
        fmt_num(Fraction(m2, n2)), k_sub, d_res
    ))

    stepA1 = fc / fm
    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Theo đề bài ta có: $%s \\cdot \\left(x - %s\\right) = %s$.\\\\
Suy ra $x - %s = %s : %s = %s$.\\\\
Vậy $x = %s + %s = %s$.
\\item Theo đề bài ta lập được đẳng thức: $x + %s x - %s = %s$.\\\\
Suy ra $%s x = %s + %s = %s$.\\\\
Vậy $x = %s : %s = %s$.
\\end{enumEX}''' % (
        fmt_num(fm), fmt_num(fa), fmt_num(fc),
        fmt_num(fa), fmt_num(fc), fmt_num(fm), fmt_num(stepA1),
        fmt_num(stepA1), fmt_num(fa), fmt_num(xA),
        fmt_num(Fraction(m2, n2)), k_sub, d_res,
        fmt_num(c2), d_res, k_sub, d_res + k_sub,
        d_res + k_sub, fmt_num(c2), xB
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
