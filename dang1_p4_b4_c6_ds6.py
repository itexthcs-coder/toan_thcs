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

def bt_dang1_p4_b4_c6_ds6(self):
    # Dạng 1: Thực hiện phép nhân phân số chứa mẫu âm, rút gọn chéo và nhân số nguyên với hỗn số
    while True:
        k1 = random.choice([2, 3, 4, 5])
        k2 = random.choice([2, 3, 5])
        u = random.choice([-5, -3, -2, 2, 3, 5])
        v = random.choice([3, 5, 7])
        if math.gcd(abs(u), k2) != 1 or math.gcd(v, k1) != 1:
            continue
        a = u * k1
        b = -k2 * random.choice([2, 3])
        c = -k2
        d = v * k1
        fA = Fraction(a, b) * Fraction(c, d)
        if fA.denominator > 1 and math.gcd(abs(a * c), abs(b * d)) > 1:
            break

    while True:
        m = random.choice([-8, -6, -5, -4, -3])
        q1 = random.choice([1, 2, 3])
        b1 = random.choice([4, 5, 6, 8, 9])
        r1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
        h_frac = Fraction(q1 * b1 + r1, b1)
        den_last = random.choice([2, 3])
        fB = Fraction(m) * h_frac * Fraction(-1, den_last)
        if fB.denominator > 1:
            break

    noidungcauhoi = ('''Thực hiện các phép nhân sau rồi rút gọn kết quả về phân số tối giản có mẫu dương:
\\begin{enumEX}[a)]{1}
\\item $A = %s \\cdot %s$.
\\item $B = %s \\cdot %s\\dfrac{%s}{%s} \\cdot \\dfrac{-1}{%s}$.
\\end{enumEX}''' % (
        _fmt_raw_frac(a, b), _fmt_raw_frac(c, d),
        _fmt_int_op(m), q1, r1, b1, den_last
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đưa phân số có mẫu âm về mẫu dương rồi nhân các tử với nhau và nhân các mẫu với nhau:\\\\
$A = %s \\cdot %s = \\dfrac{%s \\cdot %s}{%s \\cdot %s} = \\dfrac{%s}{%s} = %s$.
\\item Đổi hỗn số dương ra phân số rồi thực hiện phép nhân liên tiếp:\\\\
$%s\\dfrac{%s}{%s} = %s$.\\\\
Suy ra $B = %s \\cdot %s \\cdot \\dfrac{-1}{%s} = \\dfrac{%s \\cdot %s \\cdot (-1)}{%s \\cdot %s} = \\dfrac{%s}{%s} = %s$.
\\end{enumEX}''' % (
        fmt_num(Fraction(a, b)), _fmt_raw_frac(c, d),
        _fmt_int_op(Fraction(a, b).numerator), _fmt_int_op(c), Fraction(a, b).denominator, d,
        Fraction(a, b).numerator * c, Fraction(a, b).denominator * d, fmt_num(fA),
        q1, r1, b1, fmt_num(h_frac),
        _fmt_int_op(m), fmt_num(h_frac), den_last,
        _fmt_int_op(m), h_frac.numerator, b1, den_last,
        -m * h_frac.numerator, b1 * den_last, fmt_num(fB)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
