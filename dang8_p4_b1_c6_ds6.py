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

def bt_dang8_p4_b1_c6_ds6(self):
    # Dạng 8: Rút gọn phân số chứa tích và tổng hợp ở tử số, mẫu số (trình bày phép phân tích thừa số chung)
    a = random.choice([7, 11, 13, 17])
    b = random.choice([12, 15, 18])
    c = random.choice([4, 5, 6])
    m = b - c  # m > 0
    d = random.choice([3, 4, 5, 6])
    x1 = random.choice([3, 4])
    x2 = m - x1

    # B: (a1*b1*c1) / (d1*e1)
    p2, q2 = random.choice([(-3, 5), (2, 7), (-5, 8)])
    u2 = random.choice([4, 6, 9])
    v2 = random.choice([5, 7, 11])

    f1 = Fraction(a * m, d * m)
    noidungcauhoi = (
        'Rút gọn các phân số sau về dạng phân số tối giản có mẫu dương (không tính trực tiếp bằng máy tính):\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item $A = \\dfrac{%s \\cdot %s - %s \\cdot %s}{%s \\cdot %s + %s \\cdot %s}$.\n'
        '\\item $B = \\dfrac{(%s) \\cdot %s \\cdot %s}{%s \\cdot %s \\cdot %s}$.\n'
        '\\end{enumEX}'
        % (a, b, a, c, d, x1, d, x2, p2, u2, v2, q2, u2, v2)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đặt thừa số chung ở tử số và mẫu số:\\\\\n'
        '$A = \\dfrac{%s \\cdot (%s - %s)}{%s \\cdot (%s + %s)} = \\dfrac{%s \\cdot %s}{%s \\cdot %s} = \\dfrac{%s}{%s}$.\\\\\n'
        'Vì $%s$ và $%s$ có ước chung lớn nhất bằng $%s$ nên chia cả tử và mẫu cho $%s$, ta được $A = \\dfrac{%s}{%s}$.\n'
        '\\item Rút gọn các thừa số chung $%s$ và $%s$ ở cả tử số và mẫu số của $B$:\\\\\n'
        '$B = \\dfrac{(%s) \\cdot %s \\cdot %s}{%s \\cdot %s \\cdot %s} = \\dfrac{%s}{%s}$.\n'
        '\\end{enumEX}'
        % (a, b, c, d, x1, x2, a, m, d, m, a, d, a, d, math.gcd(a, d), math.gcd(a, d), f1.numerator, f1.denominator, u2, v2, p2, u2, v2, q2, u2, v2, p2, q2)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
