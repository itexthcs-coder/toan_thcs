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

def _fmt_raw_frac(p, q):
    return '\\dfrac{%s}{%s}' % (p, q)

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

def bt_dang6_p4_b4_c6_ds6(self):
    # Dạng 6: Tính giá trị biểu thức hỗn hợp cộng trừ nhân chia (mở rộng 6.28)
    while True:
        a = Fraction(random.choice([3, 5, 7]), random.choice([4, 6, 8]))
        b = Fraction(random.choice([2, 3, 5]), random.choice([4, 5, 8]))
        c = Fraction(random.choice([1, 2, 3]), random.choice([3, 4, 5]))
        d = Fraction(random.choice([1, 2, 3]), random.choice([2, 4, 6]))
        m = random.choice([2, 3])
        if a.denominator > 1 and b.denominator > 1 and c.denominator > 1 and d.denominator > 1:
            P = a + (b / c) - d * m
            if P.denominator > 1:
                break

    while True:
        p1 = Fraction(random.choice([-5, -3, 3, 5]), random.choice([4, 6, 8]))
        p2 = Fraction(random.choice([2, 3, 5]), random.choice([3, 4, 6]))
        p3 = Fraction(random.choice([1, 2, 3]), random.choice([2, 4, 5]))
        p4 = Fraction(random.choice([2, 3, 5]), random.choice([4, 6, 8]))
        if p1.denominator > 1 and p2.denominator > 1 and p3.denominator > 1 and p4.denominator > 1 and p2 != p3:
            Q = p1 * (p2 - p3) + p4
            if Q.denominator > 1:
                break

    noidungcauhoi = ('''Tính giá trị của các biểu thức sau (trình bày rõ thứ tự thực hiện phép tính):
\\begin{enumEX}[a)]{1}
\\item $P = %s + %s : %s - %s \\cdot %s$.
\\item $Q = %s \\cdot \\left(%s - %s\\right) + %s$.
\\end{enumEX}''' % (
        fmt_num(a), fmt_num(b), fmt_num(c), fmt_num(d), m,
        fmt_num(p1), fmt_num(p2), fmt_num(p3), fmt_num(p4)
    ))

    s1 = b / c
    s2 = d * m
    d23 = p2 - p3
    m1 = p1 * d23
    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Thực hiện phép chia và phép nhân trước, sau đó thực hiện phép cộng và phép trừ từ trái sang phải:\\\\
$P = %s + %s \\cdot %s - %s = %s + %s - %s = %s$.
\\item Thực hiện phép tính trong dấu ngoặc trước, sau đó nhân rồi mới cộng:\\\\
$Q = %s \\cdot %s + %s = %s + %s = %s$.
\\end{enumEX}''' % (
        fmt_num(a), fmt_num(b), fmt_num(Fraction(1) / c), fmt_num(s2),
        fmt_num(a), fmt_num(s1), fmt_num(s2), fmt_num(P),
        fmt_num(p1), fmt_num(d23), fmt_num(p4), fmt_num(m1), fmt_num(p4), fmt_num(Q)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
