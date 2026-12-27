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

def bt_dang2_p4_b1_c6_ds6(self):
    # Dạng 2: Kiểm tra hai cặp phân số bằng nhau bằng hai cách (tích chéo và rút gọn)
    p = random.choice([-4, -3, -2, 2, 3, 4])
    q = random.choice([5, 7, 9])
    while math.gcd(abs(p), q) != 1:
        q = 7
    k1 = random.choice([3, 4])
    k2 = random.choice([-5, -6])
    a1, b1 = p * k1, q * k1
    a2, b2 = p * k2, q * k2

    # Cap thu hai khong bang nhau
    c1, d1 = random.choice([-3, 3, -5, 5]), random.choice([4, 8])
    while math.gcd(abs(c1), d1) != 1:
        d1 = 4
    km = random.choice([2, 3])
    c2, d2 = c1 * km + 1, d1 * km

    noidungcauhoi = (
        'Kiểm tra xem các cặp phân số sau có bằng nhau không bằng \\textbf{hai cách} (Cách 1: dùng quy tắc bằng nhau; Cách 2: dùng tính chất cơ bản rút gọn về phân số tối giản có mẫu dương):\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$.\n'
        '\\item $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$.\n'
        '\\end{enumEX}'
        % (a1, b1, a2, b2, c1, d1, c2, d2)
    )

    f_c1 = Fraction(c1, d1)
    f_c2 = Fraction(c2, d2)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item \\textbf{Cách 1 (Quy tắc bằng nhau):}\\\\\n'
        'Ta có $(%s) \\cdot (%s) = %s$ và $(%s) \\cdot (%s) = %s$. Vì hai tích chéo bằng nhau nên $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\\n'
        '\\textbf{Cách 2 (Rút gọn về phân số tối giản có mẫu dương):}\\\\\n'
        'Ta có $\\dfrac{%s}{%s} = \\dfrac{(%s) : %s}{%s : %s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} = \\dfrac{(%s) : (%s)}{(%s) : (%s)} = \\dfrac{%s}{%s}$. Vậy hai phân số bằng nhau.\n'
        '\\item \\textbf{Cách 1 (Quy tắc bằng nhau):}\\\\\n'
        'Ta có $(%s) \\cdot (%s) = %s$ và $(%s) \\cdot (%s) = %s$. Vì $%s \\neq %s$ nên $\\dfrac{%s}{%s} \\neq \\dfrac{%s}{%s}$.\\\\\n'
        '\\textbf{Cách 2 (Rút gọn):}\\\\\n'
        'Phân số $\\dfrac{%s}{%s}$ đã tối giản; phân số $\\dfrac{%s}{%s}$ rút gọn tối giản bằng $\\dfrac{%s}{%s} \\neq \\dfrac{%s}{%s}$. Vậy hai phân số không bằng nhau.\n'
        '\\end{enumEX}'
        % (a1, b2, a1 * b2, b1, a2, b1 * a2, a1, b1, a2, b2, a1, b1, a1, k1, b1, k1, p, q, a2, b2, a2, k2, b2, k2, p, q, c1, d2, c1 * d2, d1, c2, d1 * c2, c1 * d2, d1 * c2, c1, d1, c2, d2, c1, d1, c2, d2, f_c2.numerator, f_c2.denominator, f_c1.numerator, f_c1.denominator)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
