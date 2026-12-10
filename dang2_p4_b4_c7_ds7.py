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
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.numerator < 0:
            return '-\\dfrac{%s}{%s}' % (abs(val.numerator), val.denominator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    if isinstance(val, Decimal):
        if val == 0:
            return '0'
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        if abs(val) < 1e-12:
            return '0'
        s = ('%g' % round(val, 6))
        if s.endswith('.0'):
            s = s[:-2]
        return s.replace('.', ',')
    return str(val)

def fmt_poly(terms, var='x'):
    if isinstance(terms, dict):
        items = sorted(terms.items(), key=lambda kv: -kv[0])
        seq = [(c, d) for d, c in items]
    else:
        seq = list(terms)
    res = []
    for coef, deg in seq:
        if coef == 0:
            continue
        if isinstance(coef, Fraction):
            num, den = coef.numerator, coef.denominator
            is_neg = num < 0
            abs_num = abs(num)
            if den == 1:
                c_str = str(abs_num)
            else:
                c_str = '\\dfrac{%s}{%s}' % (abs_num, den)
            is_one = (abs_num == 1 and den == 1)
        elif isinstance(coef, Decimal):
            is_neg = coef < 0
            abs_c = abs(coef)
            c_str = fmt_num(abs_c)
            is_one = (abs_c == 1)
        elif isinstance(coef, float):
            is_neg = coef < 0
            abs_c = abs(coef)
            c_str = fmt_num(abs_c)
            is_one = (abs(abs_c - 1.0) < 1e-9)
        else:
            is_neg = coef < 0
            abs_c = abs(coef)
            c_str = str(abs_c)
            is_one = (abs_c == 1)
        if deg == 0:
            term_body = c_str
        elif deg == 1:
            term_body = var if is_one else '%s%s' % (c_str, var)
        else:
            term_body = '%s^%s' % (var, deg) if is_one else '%s%s^%s' % (c_str, var, deg)
        if not res:
            res.append(('-%s' % term_body) if is_neg else term_body)
        else:
            res.append(('- %s' % term_body) if is_neg else ('+ %s' % term_body))
    return ' '.join(res) if res else '0'

def fmt_factor(s):
    if s.startswith('-'):
        return '(%s)' % s
    return s

def mul_poly_dicts(p, q):
    res = {}
    for dp, cp in p.items():
        for dq, cq in q.items():
            d = dp + dq
            res[d] = res.get(d, 0) + cp * cq
    return {d: c for d, c in res.items() if c != 0}

def add_poly_dicts(p, q, sign=1):
    res = {}
    for d in set(p) | set(q):
        v = p.get(d, 0) + sign * q.get(d, 0)
        if v != 0:
            res[d] = v
    return res

def eval_poly(p, x0):
    return sum(c * (x0 ** d) for d, c in p.items())

def bt_dang2_p4_b4_c7_ds7(self):
    # Dạng 2: Rút gọn biểu thức chứa phép nhân đơn thức với đa thức rồi tính giá trị và tìm x
    k = random.choice([3, 5, 7])
    b1 = random.choice([-5, -3, 3, 5])
    c1 = random.choice([2, 3, 4])
    b2 = b1 # để khử cả x^3 lẫn x^4!
    c2 = random.choice([-4, -2, 2, 4])
    while c1 == c2:
        c2 = random.choice([-5, -3, 3, 5])
    d_add = random.choice([-6, -4, 4, 6])

    # P(x) = k*x^2*(x^2 + b1*x + c1) - k*x*(x^3 + b1*x^2 + c2*x) + d_add
    # = k*(c1 - c2)*x^2 + d_add
    p1 = {2: 1, 1: b1, 0: c1}
    p2 = {3: 1, 2: b2, 1: c2}
    t1 = mul_poly_dicts({2: k}, p1)
    t2 = mul_poly_dicts({1: k}, p2)
    res = add_poly_dicts(add_poly_dicts(t1, t2, sign=-1), {0: d_add}, sign=1)
    x0 = Fraction(-1, 2)
    val_x0 = eval_poly({d: Fraction(v) for d, v in res.items()}, x0)

    # Tìm x để P(x) = target sao cho x^2 = square (1 hoặc 4 hoặc 9)
    sq_x = random.choice([1, 4, 9])
    root_x = int(math.isqrt(sq_x))
    coef_x2 = res[2]
    target = coef_x2 * sq_x + d_add

    noidungcauhoi = ('Cho biểu thức $P(x) = %sx^2(%s) - %sx(%s) %s$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Rút gọn biểu thức $P(x)$.\n'
                     '\\item Tính giá trị của $P(x)$ khi $x = -\\dfrac{1}{2}$.\n'
                     '\\item Tìm giá trị của $x$ để $P(x) = %s$.\n'
                     '\\end{enumEX}' % (k, fmt_poly(p1), k, fmt_poly(p2), ('+ %s' % d_add) if d_add > 0 else ('- %s' % abs(d_add)), target))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Khai triển từng tích và nhóm các hạng tử đồng dạng:\\\\\n'
               '$P(x) = (%s) - (%s) %s = %s$.\n'
               '\\item Thay $x = -\\dfrac{1}{2}$ vào $P(x)$ thu gọn, ta được:\\\\\n'
               '$P\\left(-\\dfrac{1}{2}\\right) = %s \\cdot \\left(-\\dfrac{1}{2}\\right)^2 %s = %s \\cdot \\dfrac{1}{4} %s = %s$.\n'
               '\\item Để $P(x) = %s$, ta có:\\\\\n'
               '$%s = %s \\Leftrightarrow %sx^2 = %s \\Leftrightarrow x^2 = %s \\Leftrightarrow x = %s$ hoặc $x = -%s$.\n'
               '\\end{enumEX}'
               % (fmt_poly(t1), fmt_poly(t2), ('+ %s' % d_add) if d_add > 0 else ('- %s' % abs(d_add)), fmt_poly(res),
                  coef_x2, ('+ %s' % d_add) if d_add > 0 else ('- %s' % abs(d_add)),
                  coef_x2, ('+ %s' % d_add) if d_add > 0 else ('- %s' % abs(d_add)), fmt_num(val_x0),
                  target, fmt_poly(res), target, coef_x2, target - d_add, sq_x, root_x, root_x))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
