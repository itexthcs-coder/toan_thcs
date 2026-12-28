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

def bt_dang4_p4_b5_c6_ds6(self):
    # Dạng 4: Tính giá trị biểu thức ôn tập chương VI theo thứ tự phép tính (mở rộng Bài 6.38)
    while True:
        a1 = Fraction(random.choice([-3, -2, -1]), random.choice([2, 4, 6]))
        a2 = Fraction(random.choice([3, 5, 7]), random.choice([4, 6, 8]))
        a3 = Fraction(random.choice([1, 2, 3]), random.choice([3, 5, 12]))
        resA = a1 + a2 - a3
        if a1.denominator > 1 and a2.denominator > 1 and a3.denominator > 1 and resA.denominator > 1:
            break

    while True:
        c1 = Fraction(random.choice([2, 3, 4]), random.choice([5, 7]))
        c2 = Fraction(random.choice([1, 2, 3]), random.choice([3, 4, 5]))
        c3 = Fraction(random.choice([3, 5, 7]), random.choice([4, 5, 8]))
        c4 = Fraction(random.choice([1, 2, 3]), random.choice([4, 6, 9]))
        if c1.denominator > 1 and c2.denominator > 1 and c3.denominator > 1 and c4.denominator > 1:
            prod = c2 * c3
            resB = c1 / prod + c4
            if resB.denominator > 1:
                break

    noidungcauhoi = ('''Tính giá trị của các biểu thức sau (viết kết quả dưới dạng phân số tối giản):
\\begin{enumEX}[a)]{1}
\\item $A = %s + %s - %s$.
\\item $B = %s : \\left(%s \\cdot %s\\right) + %s$.
\\end{enumEX}''' % (
        fmt_num(a1), fmt_num(a2), fmt_num(a3),
        fmt_num(c1), fmt_num(c2), fmt_num(c3), fmt_num(c4)
    ))

    mcA = math.lcm(a1.denominator, a2.denominator, a3.denominator)
    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Quy đồng về mẫu chung $\\text{BCNN}(%s, %s, %s) = %s$:\\\\
$A = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = %s$.
\\item Thực hiện phép nhân trong ngoặc trước, rồi chia, cuối cùng mới cộng:\\\\
$B = %s : %s + %s = %s + %s = %s$.
\\end{enumEX}''' % (
        a1.denominator, a2.denominator, a3.denominator, mcA,
        a1.numerator * (mcA // a1.denominator), mcA,
        a2.numerator * (mcA // a2.denominator), mcA,
        a3.numerator * (mcA // a3.denominator), mcA,
        fmt_num(resA),
        fmt_num(c1), fmt_num(prod), fmt_num(c4), fmt_num(c1 / prod), fmt_num(c4), fmt_num(resB)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
