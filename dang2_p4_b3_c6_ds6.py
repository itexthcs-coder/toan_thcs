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

def bt_dang2_p4_b3_c6_ds6(self):
    # Dạng 2: Tìm số đối của các phân số (chứa mẫu âm, chưa tối giản) và số đối của tổng hiệu
    while True:
        b1 = random.choice([3, 4, 5, 6, 7])
        a1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
        b2 = random.choice([4, 5, 6, 8, 9])
        a2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
        b3 = random.choice([3, 4, 5, 6])
        a3 = random.choice([i for i in range(1, b3) if math.gcd(i, b3) == 1])
        if len({Fraction(a1, b1), Fraction(a2, b2), Fraction(a3, b3)}) == 3:
            break

    k1 = random.randint(2, 3)
    s_raw = (a1 * k1, -b1 * k1)  # am
    s_pos = (a2, b2)             # duong
    s_neg = (-a3, b3)            # am

    f_sum = Fraction(-a1, b1) + Fraction(a2, b2)
    while f_sum == 0 or f_sum.denominator == 1:
        b2 = random.choice([5, 7, 11])
        a2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
        f_sum = Fraction(-a1, b1) + Fraction(a2, b2)
    s_pos = (a2, b2)
    f_opp = -f_sum

    noidungcauhoi = ('''Cho các phân số: $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$ và $0$.
\\begin{enumEX}[a)]{1}
\\item Tìm số đối (dưới dạng phân số tối giản có mẫu dương) của mỗi số đã cho.
\\item Tính tổng $S = \\dfrac{%s}{%s} + \\dfrac{%s}{%s}$ và tìm số đối của $S$, kiểm chứng lại tổng của $S$ và số đối vừa tìm bằng $0$.
\\end{enumEX}''' % (s_raw[0], s_raw[1], s_pos[0], s_pos[1], s_neg[0], s_neg[1], s_raw[0], s_raw[1], s_pos[0], s_pos[1]))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Rút gọn (nếu cần) và xác định số đối của từng số:\\\\
- Vì $\\dfrac{%s}{%s} = \\dfrac{-%s}{%s}$ nên số đối của $\\dfrac{%s}{%s}$ là $\\dfrac{%s}{%s}$.\\\\
- Số đối của $\\dfrac{%s}{%s}$ là $\\dfrac{-%s}{%s}$.\\\\
- Số đối của $\\dfrac{%s}{%s}$ là $\\dfrac{%s}{%s}$.\\\\
- Số đối của $0$ là chính số $0$.
\\item Tính tổng: $S = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{-%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Do đó số đối của $S$ là $\\dfrac{%s}{%s}$.\\\\
Kiểm chứng: $\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s + (%s)}{%s} = 0$.
\\end{enumEX}''' % (
        s_raw[0], s_raw[1], a1, b1, s_raw[0], s_raw[1], a1, b1,
        s_pos[0], s_pos[1], s_pos[0], s_pos[1],
        s_neg[0], s_neg[1], -s_neg[0], s_neg[1],
        s_raw[0], s_raw[1], s_pos[0], s_pos[1], a1, b1, s_pos[0], s_pos[1], f_sum.numerator, f_sum.denominator,
        f_opp.numerator, f_opp.denominator,
        f_sum.numerator, f_sum.denominator, f_opp.numerator, f_opp.denominator, f_sum.numerator, f_opp.numerator, f_sum.denominator
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
