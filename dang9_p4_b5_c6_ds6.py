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

def bt_dang9_p4_b5_c6_ds6(self):
    # Dạng 9: Hoàn thiện chuỗi phân số bằng nhau (mở rộng Bài 6.44) và kiểm chứng
    while True:
        p = random.choice([3, 5, 7])
        q = random.choice([4, 6, 8, 9])
        if math.gcd(p, q) == 1:
            break
    k1 = random.choice([2, 3])
    k2 = random.choice([5, 7, 9])
    k3 = 2 * k1
    k4 = random.choice([4, 5])
    a0, b0 = -p * k1, q * k1
    c_den = q * k2
    x_ans = -p * k2
    d_num = p * k3
    y_ans = -q * k3
    e_den = q * k4
    z_ans = -p * k4

    noidungcauhoi = ('''Cho dãy bốn phân số bằng nhau: $\\dfrac{%s}{%s} = \\dfrac{x}{%s} = \\dfrac{%s}{y} = \\dfrac{z}{%s}$.
\\begin{enumEX}[a)]{1}
\\item Rút gọn phân số đầu tiên về dạng tối giản rồi tìm các số nguyên $x, y, z$.
\\item Tính giá trị của biểu thức $P = x + y - z$.
\\end{enumEX}''' % (a0, b0, c_den, d_num, e_den))

    P_val = x_ans + y_ans - z_ans
    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Rút gọn phân số đã biết cho $%s$: $\\dfrac{%s}{%s} = \\dfrac{-%s}{%s}$.\\\\
Từ $\\dfrac{-%s}{%s} = \\dfrac{x}{%s}$ (nhân tử và mẫu với $%s$) suy ra $x = %s$.\\\\
Từ $\\dfrac{-%s}{%s} = \\dfrac{%s}{y}$ (nhân tử và mẫu với $-%s$) suy ra $y = %s$.\\\\
Từ $\\dfrac{-%s}{%s} = \\dfrac{z}{%s}$ (nhân tử và mẫu với $%s$) suy ra $z = %s$.
\\item Giá trị của biểu thức là: $P = (%s) + (%s) - (%s) = %s$.
\\end{enumEX}''' % (
        k1, a0, b0, p, q,
        p, q, c_den, k2, x_ans,
        p, q, d_num, k3, y_ans,
        p, q, e_den, k4, z_ans,
        x_ans, y_ans, z_ans, P_val
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
