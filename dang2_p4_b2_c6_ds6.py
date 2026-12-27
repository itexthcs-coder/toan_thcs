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

def bt_dang2_p4_b2_c6_ds6(self):
    # Dạng 2: Rút gọn các phân số chưa tối giản về mẫu dương rồi quy đồng mẫu chung nhỏ nhất
    while True:
        b1, b2, b3 = random.sample([3, 4, 5, 6, 8, 9, 10, 12], 3)
        mc = math.lcm(b1, b2, b3)
        if not (18 <= mc <= 72):
            continue
        a1 = random.choice([i for i in range(-b1 + 1, b1) if i != 0 and math.gcd(abs(i), b1) == 1])
        a2 = random.choice([i for i in range(-b2 + 1, b2) if i != 0 and math.gcd(abs(i), b2) == 1])
        a3 = random.choice([i for i in range(1, b3) if math.gcd(i, b3) == 1])
        k1 = random.randint(2, 5)
        k2 = random.choice([-4, -3, -2, 2, 3, 4])
        k3 = random.randint(2, 5)
        f1 = Fraction(a1, b1)
        f2 = Fraction(a2, b2)
        f3 = Fraction(a3, b3)
        if len({f1, f2, f3}) == 3:
            break

    t1, m1 = a1 * k1, b1 * k1
    t2, m2 = a2 * k2, b2 * k2
    t3, m3 = a3 * k3, b3 * k3
    ts1, ts2, ts3 = mc // b1, mc // b2, mc // b3
    n1, n2, n3 = a1 * ts1, a2 * ts2, a3 * ts3

    items = [
        (f1, '\\dfrac{%s}{%s}' % (t1, m1), n1),
        (f2, '\\dfrac{%s}{%s}' % (t2, m2), n2),
        (f3, '\\dfrac{%s}{%s}' % (t3, m3), n3),
    ]
    sorted_items = sorted(items, key=lambda x: x[0], reverse=True)
    order_mc = ' > '.join(['\\dfrac{%s}{%s}' % (it[2], mc) for it in sorted_items])
    order_orig = ' > '.join([it[1] for it in sorted_items])

    noidungcauhoi = ('''Cho ba phân số $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$.
\\begin{enumEX}[a)]{1}
\\item Rút gọn các phân số trên về dạng phân số tối giản có mẫu số dương.
\\item Quy đồng mẫu số các phân số sau khi rút gọn rồi sắp xếp các phân số ban đầu theo thứ tự từ lớn đến bé.
\\end{enumEX}''' % (t1, m1, t2, m2, t3, m3))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Rút gọn từng phân số về tối giản có mẫu dương:\\\\
- $\\dfrac{%s}{%s} = \\dfrac{(%s) : %s}{%s : %s} = \\dfrac{%s}{%s}$;\\\\
- $\\dfrac{%s}{%s} = \\dfrac{(%s) : (%s)}{(%s) : (%s)} = \\dfrac{%s}{%s}$;\\\\
- $\\dfrac{%s}{%s} = \\dfrac{%s : %s}{%s : %s} = \\dfrac{%s}{%s}$.
\\item Mẫu số chung nhỏ nhất của ba phân số tối giản là $\\text{BCNN}(%s, %s, %s) = %s$.\\\\
Quy đồng mẫu chung $%s$:\\\\
- $\\dfrac{%s}{%s} = \\dfrac{(%s) \\cdot %s}{%s \\cdot %s} = \\dfrac{%s}{%s}$;\\\\
- $\\dfrac{%s}{%s} = \\dfrac{(%s) \\cdot %s}{%s \\cdot %s} = \\dfrac{%s}{%s}$;\\\\
- $\\dfrac{%s}{%s} = \\dfrac{%s \\cdot %s}{%s \\cdot %s} = \\dfrac{%s}{%s}$.\\\\
Vì $%s > %s > %s$ nên $%s$.\\\\
Vậy thứ tự từ lớn đến bé là: $%s$.
\\end{enumEX}''' % (
        t1, m1, t1, k1, m1, k1, a1, b1,
        t2, m2, t2, k2, m2, k2, a2, b2,
        t3, m3, t3, k3, m3, k3, a3, b3,
        b1, b2, b3, mc, mc,
        a1, b1, a1, ts1, b1, ts1, n1, mc,
        a2, b2, a2, ts2, b2, ts2, n2, mc,
        a3, b3, a3, ts3, b3, ts3, n3, mc,
        sorted_items[0][2], sorted_items[1][2], sorted_items[2][2],
        order_mc, order_orig
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
