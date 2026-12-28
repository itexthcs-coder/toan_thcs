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

def bt_dang3_p4_b4_c6_ds6(self):
    # Dạng 3: Trình bày tính giá trị biểu thức theo hai cách (trong ngoặc trước và tính chất phân phối)
    while True:
        fa = Fraction(random.choice([-5, -3, 3, 5, 7]), random.choice([4, 6, 8, 9]))
        fc = Fraction(random.choice([3, 5, 7]), random.choice([4, 5, 6]))
        fe = Fraction(random.choice([-5, -3, -2, 2, 3]), random.choice([3, 4, 5]))
        if fa.denominator > 1 and fc.denominator > 1 and fe.denominator > 1 and fc != fe and fc + fe != 0 and fc - fe != 0:
            break

    s_in = fc + fe
    res1 = fa * s_in
    p1, p2 = fa * fc, fa * fe

    d_in = fc - fe
    res2 = d_in / fa
    q1, q2 = fc / fa, fe / fa

    noidungcauhoi = ('''Tính giá trị của mỗi biểu thức sau bằng hai cách khác nhau rồi đối chiếu kết quả:
\\begin{enumEX}[a)]{1}
\\item $A = %s \\cdot \\left(%s + %s\\right)$.
\\item $B = \\left(%s - %s\\right) : %s$.
\\end{enumEX}''' % (
        fmt_num(fa), fmt_num(fc), fmt_num(fe),
        fmt_num(fc), fmt_num(fe), fmt_num(fa)
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item \\textit{Cách 1 (Tính trong ngoặc trước):}\\\\
$A = %s \\cdot \\left(%s + %s\\right) = %s \\cdot %s = %s$.\\\\
\\textit{Cách 2 (Áp dụng tính chất phân phối của phép nhân đối với phép cộng):}\\\\
$A = %s \\cdot %s + %s \\cdot %s = %s + %s = %s$.\\\\
Cả hai cách đều cho kết quả $A = %s$.
\\item \\textit{Cách 1 (Tính trong ngoặc trước):}\\\\
$B = \\left(%s - %s\\right) : %s = %s : %s = %s \\cdot %s = %s$.\\\\
\\textit{Cách 2 (Đổi phép chia thành phép nhân nghịch đảo rồi phân phối):}\\\\
$B = \\left(%s - %s\\right) \\cdot %s = %s \\cdot %s - %s \\cdot %s = %s - %s = %s$.\\\\
Cả hai cách đều cho kết quả $B = %s$.
\\end{enumEX}''' % (
        fmt_num(fa), fmt_num(fc), fmt_num(fe), fmt_num(fa), fmt_num(s_in), fmt_num(res1),
        fmt_num(fa), fmt_num(fc), fmt_num(fa), fmt_num(fe), fmt_num(p1), fmt_num(p2), fmt_num(res1),
        fmt_num(res1),
        fmt_num(fc), fmt_num(fe), fmt_num(fa), fmt_num(d_in), fmt_num(fa), fmt_num(d_in), fmt_num(Fraction(1) / fa), fmt_num(res2),
        fmt_num(fc), fmt_num(fe), fmt_num(Fraction(1) / fa), fmt_num(fc), fmt_num(Fraction(1) / fa), fmt_num(fe), fmt_num(Fraction(1) / fa), fmt_num(q1), fmt_num(q2), fmt_num(res2),
        fmt_num(res2)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
