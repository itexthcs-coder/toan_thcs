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

def bt_dang1_p4_b3_c6_ds6(self):
    # Dạng 1: Thực hiện phép cộng phân số cùng mẫu và khác mẫu (gồm mẫu âm và số nguyên)
    while True:
        m = random.choice([12, 15, 18, 20])
        a1 = random.choice([i for i in range(-m + 1, 0) if math.gcd(abs(i), m) == 1])
        a2 = random.choice([i for i in range(1, m) if math.gcd(i, m) == 1])
        f_a = Fraction(a1 + a2, m)
        if f_a != 0 and math.gcd(abs(a1 + a2), m) > 1 and f_a.denominator > 1:
            break

    while True:
        b1, b2 = random.sample([4, 6, 8, 9, 10, 12], 2)
        if b1 % b2 == 0 or b2 % b1 == 0 or math.lcm(b1, b2) > 36:
            continue
        p1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
        p2 = random.choice([i for i in range(-b2 + 1, b2) if i != 0 and math.gcd(abs(i), b2) == 1])
        k_int = random.choice([-3, -2, 2, 3])
        f_b = Fraction(-p1, b1) + Fraction(p2, b2) + Fraction(k_int, 1)
        if f_b.denominator > 1:
            break

    mc = math.lcm(b1, b2)
    n1 = -p1 * (mc // b1)
    n2 = p2 * (mc // b2)
    n3 = k_int * mc

    noidungcauhoi = ('''Thực hiện các phép cộng sau (viết kết quả dưới dạng phân số tối giản có mẫu dương):
\\begin{enumEX}[a)]{1}
\\item $A = \\dfrac{%s}{%s} + \\dfrac{%s}{%s}$.
\\item $B = \\dfrac{%s}{-%s} + \\dfrac{%s}{%s} + (%s)$.
\\end{enumEX}''' % (a1, m, a2, m, p1, b1, p2, b2, k_int))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Cộng hai phân số cùng mẫu rồi rút gọn:\\\\
$A = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{(%s) + %s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.
\\item Đưa phân số có mẫu âm về mẫu dương $\\dfrac{%s}{-%s} = \\dfrac{-%s}{%s}$ và viết số nguyên $%s = \\dfrac{%s}{1}$.\\\\
Quy đồng về mẫu số chung $\\text{BCNN}(%s, %s, 1) = %s$:\\\\
$B = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{(%s) + (%s) + (%s)}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.
\\end{enumEX}''' % (
        a1, m, a2, m, a1, a2, m, a1 + a2, m, f_a.numerator, f_a.denominator,
        p1, b1, p1, b1, k_int, k_int,
        b1, b2, mc,
        n1, mc, n2, mc, n3, mc, n1, n2, n3, mc, n1 + n2 + n3, mc, f_b.numerator, f_b.denominator
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
