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

def bt_dang4_p4_b2_c6_ds6(self):
    # Dạng 4: So sánh cặp phân số bằng hai cách khác nhau (quy đồng mẫu vs trung gian / cùng tử)
    b1 = random.choice([4, 6, 8, 9, 10])
    a1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
    b2 = random.choice([x for x in [4, 6, 8, 9, 10, 12] if x != b1])
    a2 = random.choice([i for i in range(b2 + 1, 2 * b2) if math.gcd(i, b2) == 1])
    mc1 = math.lcm(b1, b2)
    n1_a, n2_a = a1 * (mc1 // b1), a2 * (mc1 // b2)

    # Cap thu hai: cung co the quy dong mau hoac quy dong tu duong
    while True:
        x1, x2 = random.sample([2, 3, 4, 5], 2)
        y1 = random.choice([i for i in range(5, 13) if math.gcd(x1, i) == 1])
        y2 = random.choice([i for i in range(5, 13) if math.gcd(x2, i) == 1])
        if Fraction(x1, y1) != Fraction(x2, y2):
            break
    mc_m = math.lcm(y1, y2)
    mc_t = math.lcm(x1, x2)
    p1_m, p2_m = x1 * (mc_m // y1), x2 * (mc_m // y2)
    q1_t, q2_t = y1 * (mc_t // x1), y2 * (mc_t // x2)
    sym_b = '>' if Fraction(x1, y1) > Fraction(x2, y2) else '<'
    sym_q = '<' if q1_t > q2_t else '>'

    noidungcauhoi = ('''Hãy so sánh mỗi cặp phân số sau bằng \\textbf{hai cách}:
\\begin{enumEX}[a)]{1}
\\item $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ (Cách 1: Quy đồng mẫu số; Cách 2: So sánh với số $1$).
\\item $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ (Cách 1: Quy đồng mẫu số; Cách 2: Quy đồng tử số).
\\end{enumEX}''' % (a1, b1, a2, b2, x1, y1, x2, y2))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item \\textbf{Cách 1 (Quy đồng mẫu số):}\\\\
Mẫu số chung là $\\text{BCNN}(%s, %s) = %s$.\\\\
Ta có $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Vì $%s < %s$ nên $\\dfrac{%s}{%s} < \\dfrac{%s}{%s}$.\\\\
\\textbf{Cách 2 (So sánh với số $1$):}\\\\
Vì $%s < %s$ nên $\\dfrac{%s}{%s} < 1$; vì $%s > %s$ nên $\\dfrac{%s}{%s} > 1$.\\\\
Từ đó suy ra $\\dfrac{%s}{%s} < 1 < \\dfrac{%s}{%s}$, hay $\\dfrac{%s}{%s} < \\dfrac{%s}{%s}$.
\\item \\textbf{Cách 1 (Quy đồng mẫu số):}\\\\
Mẫu số chung là $\\text{BCNN}(%s, %s) = %s$.\\\\
Ta có $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Vì $%s %s %s$ nên $\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$.\\\\
\\textbf{Cách 2 (Quy đồng tử số):}\\\\
Tử số chung là $\\text{BCNN}(%s, %s) = %s$.\\\\
Ta có $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Vì hai phân số dương có cùng tử số $%s > 0$ và $%s %s %s$ nên $\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$, tức là $\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$.
\\end{enumEX}''' % (
        b1, b2, mc1, a1, b1, n1_a, mc1, a2, b2, n2_a, mc1, n1_a, n2_a, a1, b1, a2, b2,
        a1, b1, a1, b1, a2, b2, a2, b2, a1, b1, a2, b2, a1, b1, a2, b2,
        y1, y2, mc_m, x1, y1, p1_m, mc_m, x2, y2, p2_m, mc_m, p1_m, sym_b, p2_m, x1, y1, sym_b, x2, y2,
        x1, x2, mc_t, x1, y1, mc_t, q1_t, x2, y2, mc_t, q2_t,
        mc_t, q1_t, sym_q, q2_t, mc_t, q1_t, sym_b, mc_t, q2_t, x1, y1, sym_b, x2, y2
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
