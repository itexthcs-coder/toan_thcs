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

def bt_dang1_p4_b5_c6_ds6(self):
    # Dạng 1: Thực hiện và đối chiếu hai bài toán phân số với số nguyên âm, hỗn số và phân số âm
    while True:
        f1 = Fraction(random.choice([2, 3, 4]), random.choice([5, 7, 9]))
        a = -random.choice([15, 20, 25, 28, 35, 36])
        v1 = a * f1

        q1 = random.choice([1, 2, 3])
        k1 = random.choice([3, 4, 5])
        r1 = random.choice([i for i in range(1, k1) if math.gcd(i, k1) == 1])
        H = Fraction(q1 * k1 + r1, k1)
        f2 = Fraction(random.choice([2, 3, 5]), random.choice([4, 6, 7]))
        v2 = H * f2

        f3 = Fraction(random.choice([2, 3, 4]), random.choice([5, 7, 9]))
        b = Fraction(random.choice([-9, -7, -5, -4]), random.choice([3, 5, 8]))
        x_val = b / f3
        if f1.denominator > 1 and f2.denominator > 1 and f3.denominator > 1 and b.denominator > 1 and x_val.denominator > 1:
            break

    h_tex = '%s\\dfrac{%s}{%s}' % (q1, r1, k1)
    noidungcauhoi = ('''Thực hiện các bài toán về phân số sau đây:
\\begin{enumEX}[a)]{1}
\\item Tính $%s$ của $%s$ và $%s$ của hỗn số dương $%s$.
\\item Tìm phân số $x$ biết $%s$ của $x$ bằng $%s$, sau đó kiểm chứng lại kết quả bằng phép nhân.
\\end{enumEX}''' % (
        fmt_num(f1), a, fmt_num(f2), h_tex,
        fmt_num(f3), fmt_num(b)
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Giá trị $%s$ của $%s$ là: $(%s) \\cdot %s = %s$.\\\\
Đổi hỗn số $%s = %s$. Giá trị $%s$ của $%s$ là: $%s \\cdot %s = %s$.
\\item Số $x$ cần tìm là: $x = %s : %s = %s \\cdot %s = %s$.\\\\
Kiểm chứng: $%s \\cdot %s = %s$ (đúng với giả thiết).
\\end{enumEX}''' % (
        fmt_num(f1), a, a, fmt_num(f1), fmt_num(v1),
        h_tex, fmt_num(H), fmt_num(f2), h_tex, fmt_num(H), fmt_num(f2), fmt_num(v2),
        fmt_num(b), fmt_num(f3), fmt_num(b), fmt_num(Fraction(1) / f3), fmt_num(x_val),
        fmt_num(x_val), fmt_num(f3), fmt_num(b)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
