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

def bt_dang3_p4_b1_c6_ds6(self):
    # Dạng 3: Rút gọn các phân số theo hai cách (từng bước và dùng ƯCLN), đưa về mẫu dương hoặc số nguyên
    p1, q1 = random.choice([(-3, 4), (-5, 6), (2, 7), (-3, 5)])
    k1a, k1b = random.choice([(2, 3), (3, 4), (2, 5)])
    k1 = k1a * k1b
    a1, b1 = p1 * k1, -q1 * k1  # mau am

    val2 = random.choice([-4, -3, 3, 5])
    m2 = random.choice([-8, -6, -5, -4])
    a2, b2 = val2 * m2, m2

    p3, q3 = random.choice([(-5, 8), (4, 9), (-7, 12)])
    k3 = random.choice([4, 6, 9])
    a3, b3 = p3 * k3, q3 * k3

    noidungcauhoi = (
        'Rút gọn các phân số sau về dạng tối giản có mẫu số dương (hoặc số nguyên nếu chia hết):\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item $A = \\dfrac{%s}{%s}$ (trình bày theo hai cách: rút gọn dần qua nhiều bước và rút gọn một lần).\n'
        '\\item $B = \\dfrac{%s}{%s}$ và $C = \\dfrac{%s}{%s}$.\n'
        '\\end{enumEX}'
        % (a1, b1, a2, b2, a3, b3)
    )

    f1 = Fraction(a1, b1)
    step1_n, step1_d = a1 // (-k1a), b1 // (-k1a)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item \\textbf{Cách 1 (Rút gọn dần từng bước):}\\\\\n'
        '$A = \\dfrac{%s}{%s} = \\dfrac{(%s) : (-%s)}{(%s) : (-%s)} = \\dfrac{%s}{%s} = \\dfrac{(%s) : %s}{%s : %s} = \\dfrac{%s}{%s}$.\\\\\n'
        '\\textbf{Cách 2 (Rút gọn một lần bằng $-\\text{ƯCLN}(|%s|, |%s|) = -%s$):}\\\\\n'
        '$A = \\dfrac{%s}{%s} = \\dfrac{(%s) : (-%s)}{(%s) : (-%s)} = \\dfrac{%s}{%s}$.\n'
        '\\item Ta có $B = \\dfrac{%s}{%s} = \\dfrac{(%s) : (%s)}{(%s) : (%s)} = \\dfrac{%s}{1} = %s$.\\\\\n'
        'Với $C = \\dfrac{%s}{%s}$, chia cả tử số và mẫu số cho $\\text{ƯCLN}(|%s|, |%s|) = %s$, ta được:\\\\\n'
        '$C = \\dfrac{(%s) : %s}{%s : %s} = \\dfrac{%s}{%s}$.\n'
        '\\end{enumEX}'
        % (a1, b1, a1, k1a, b1, k1a, step1_n, step1_d, step1_n, k1b, step1_d, k1b, f1.numerator, f1.denominator, a1, b1, k1, a1, b1, a1, k1, b1, k1, f1.numerator, f1.denominator, a2, b2, a2, b2, b2, b2, val2, val2, a3, b3, a3, b3, k3, a3, k3, b3, k3, p3, q3)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
