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

def bt_dang3_p4_b3_c6_ds6(self):
    # Dạng 3: Trình bày phép trừ phân số bằng hai cách (quy đồng trừ trực tiếp vs cộng số đối)
    while True:
        b1, b2 = random.sample([4, 6, 8, 9, 10, 12], 2)
        if b1 % b2 == 0 or b2 % b1 == 0 or math.lcm(b1, b2) > 36:
            continue
        a1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
        a2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
        res_a = Fraction(a1, b1) - Fraction(-a2, b2)
        res_b = Fraction(-a1, b1) - Fraction(a2, b2)
        if res_a.denominator > 1 and res_b.denominator > 1:
            break

    mc = math.lcm(b1, b2)
    n1 = a1 * (mc // b1)
    n2 = a2 * (mc // b2)

    noidungcauhoi = ('''Hãy thực hiện các phép tính sau bằng \\textbf{hai cách} (Cách 1: Quy đồng mẫu rồi trừ tử số; Cách 2: Áp dụng quy tắc cộng với số đối):
\\begin{enumEX}[a)]{1}
\\item $P = \\dfrac{%s}{%s} - \\dfrac{-%s}{%s}$.
\\item $Q = \\dfrac{-%s}{%s} - \\dfrac{%s}{%s}$.
\\end{enumEX}''' % (a1, b1, a2, b2, a1, b1, a2, b2))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item \\textbf{Cách 1 (Quy đồng trực tiếp và trừ tử):}\\\\
$P = \\dfrac{%s}{%s} - \\dfrac{-%s}{%s} = \\dfrac{%s}{%s} - \\dfrac{-%s}{%s} = \\dfrac{%s - (-%s)}{%s} = \\dfrac{%s + %s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
\\textbf{Cách 2 (Cộng với số đối):}\\\\
Số đối của $\\dfrac{-%s}{%s}$ là $\\dfrac{%s}{%s}$, nên:\\\\
$P = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.
\\item \\textbf{Cách 1 (Quy đồng trực tiếp và trừ tử):}\\\\
$Q = \\dfrac{-%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{-%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{-%s - %s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
\\textbf{Cách 2 (Cộng với số đối):}\\\\
Số đối của $\\dfrac{%s}{%s}$ là $\\dfrac{-%s}{%s}$, nên:\\\\
$Q = \\dfrac{-%s}{%s} + \\dfrac{-%s}{%s} = \\dfrac{-%s}{%s} + \\dfrac{-%s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.
\\end{enumEX}''' % (
        a1, b1, a2, b2, n1, mc, n2, mc, n1, n2, mc, n1, n2, mc, n1 + n2, mc, res_a.numerator, res_a.denominator,
        a2, b2, a2, b2, a1, b1, a2, b2, n1, mc, n2, mc, n1 + n2, mc, res_a.numerator, res_a.denominator,
        a1, b1, a2, b2, n1, mc, n2, mc, n1, n2, mc, -n1 - n2, mc, res_b.numerator, res_b.denominator,
        a2, b2, a2, b2, a1, b1, a2, b2, n1, mc, n2, mc, -n1 - n2, mc, res_b.numerator, res_b.denominator
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
