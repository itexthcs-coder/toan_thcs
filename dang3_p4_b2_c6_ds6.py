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

def bt_dang3_p4_b2_c6_ds6(self):
    # Dạng 3: Quy đồng mẫu hai phân số có mẫu dưới dạng tích các lũy thừa nguyên tố và so sánh
    cfgs = [
        ((2, 2, 0), (1, 1, 1), (2, 2, 1)),
        ((3, 1, 0), (2, 2, 0), (3, 2, 1)),
        ((2, 1, 1), (1, 2, 0), (2, 2, 1)),
        ((2, 2, 0), (3, 1, 0), (3, 2, 0)),
        ((3, 1, 0), (1, 1, 1), (3, 1, 1))
    ]
    e1, e2, em = random.choice(cfgs)

    def fmt_pow(e):
        parts = []
        for base, exp in zip([2, 3, 5], e):
            if exp == 1:
                parts.append(str(base))
            elif exp > 1:
                parts.append('%s^{%s}' % (base, exp))
        return ' \\cdot '.join(parts)

    def val(e):
        return (2 ** e[0]) * (3 ** e[1]) * (5 ** e[2])

    m1, m2, mc = val(e1), val(e2), val(em)
    ts1, ts2 = mc // m1, mc // m2
    e_ts1 = tuple(em[i] - e1[i] for i in range(3))
    e_ts2 = tuple(em[i] - e2[i] for i in range(3))

    primes_ok = [7, 11, 13, 17, 19, -7, -11, -13]
    a1, a2 = random.sample(primes_ok, 2)
    n1, n2 = a1 * ts1, a2 * ts2
    sym = '>' if n1 > n2 else '<'
    s1, s2, sm = fmt_pow(e1), fmt_pow(e2), fmt_pow(em)

    noidungcauhoi = ('''Cho hai phân số $A = \\dfrac{%s}{%s}$ và $B = \\dfrac{%s}{%s}$.
\\begin{enumEX}[a)]{1}
\\item Tìm mẫu số chung nhỏ nhất (viết dưới dạng tích các thừa số nguyên tố và tính giá trị) rồi xác định thừa số phụ của mỗi phân số.
\\item Quy đồng mẫu số hai phân số $A$ và $B$, từ đó so sánh $A$ và $B$.
\\end{enumEX}''' % (a1, s1, a2, s2))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Các tử số $%s$ và $%s$ đều không chia hết cho $2, 3, 5$ nên hai phân số đã cho đều tối giản.\\\\
Mẫu số chung nhỏ nhất là tích các thừa số nguyên tố chung và riêng với số mũ lớn nhất:\\\\
$M = %s = %s$.\\\\
Thừa số phụ tương ứng là:\\\\
- Với phân số $A$: $%s : (%s) = %s = %s$ (vì $%s = %s$);\\\\
- Với phân số $B$: $%s : (%s) = %s = %s$ (vì $%s = %s$).
\\item Quy đồng mẫu chung $M = %s$:\\\\
$A = \\dfrac{%s}{%s} = \\dfrac{(%s) \\cdot %s}{%s} = \\dfrac{%s}{%s}$;\\\\
$B = \\dfrac{%s}{%s} = \\dfrac{(%s) \\cdot %s}{%s} = \\dfrac{%s}{%s}$.\\\\
Vì $%s %s %s$ và mẫu chung $%s > 0$ nên $A %s B$, tức là $\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$.
\\end{enumEX}''' % (
        a1, a2, sm, mc,
        sm, s1, fmt_pow(e_ts1) if any(e_ts1) else '1', ts1, s1, m1,
        sm, s2, fmt_pow(e_ts2) if any(e_ts2) else '1', ts2, s2, m2,
        mc,
        a1, m1, a1, ts1, mc, n1, mc,
        a2, m2, a2, ts2, mc, n2, mc,
        n1, sym, n2, mc, sym, a1, s1, sym, a2, s2
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
