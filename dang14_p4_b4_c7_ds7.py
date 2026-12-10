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

def bt_dang14_p4_b4_c7_ds7(self):
    # Dạng 14: Xác định hệ số của x^3 và x^2 trong tích đa thức và tính tổng các hệ số không cần khai triển hết
    a3 = random.choice([2, 3, -2, -3])
    a2 = random.choice([-4, -3, 2, 3, 4])
    a1 = random.choice([-5, -2, 2, 5])
    a0 = random.choice([-4, -3, 3, 4])

    b2 = random.choice([2, 3])
    b1 = random.choice([-4, -2, 2, 4])
    b0 = random.choice([-5, -3, 3, 5])

    p = {3: a3, 2: a2, 1: a1, 0: a0}
    q = {2: b2, 1: b1, 0: b0}
    prod = mul_poly_dicts(p, q)
    c3 = prod.get(3, 0)
    c2 = prod.get(2, 0)
    p1 = eval_poly(p, 1)
    q1 = eval_poly(q, 1)
    sum_c = p1 * q1

    noidungcauhoi = ('Cho hai đa thức $P(x) = %s$ và $Q(x) = %s$. Không cần thực hiện toàn bộ phép nhân đa thức, hãy:\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Tìm hệ số của $x^3$ và hệ số của $x^2$ trong đa thức tích $P(x) \\cdot Q(x)$.\n'
                     '\\item Tính tổng tất cả các hệ số của đa thức tích $P(x) \\cdot Q(x)$.\n'
                     '\\end{enumEX}' % (fmt_poly(p), fmt_poly(q)))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Các tích tạo ra hạng tử $x^3$ là: $(%s) \\cdot (%s) + (%s) \\cdot (%s) + (%s) \\cdot (%s) = %sx^3$, nên hệ số của $x^3$ là $%s$.\\\\\n'
               'Các tích tạo ra hạng tử $x^2$ là: $(%s) \\cdot (%s) + (%s) \\cdot (%s) + (%s) \\cdot (%s) = %sx^2$, nên hệ số của $x^2$ là $%s$.\n'
               '\\item Tổng tất cả các hệ số của một đa thức bằng giá trị của đa thức đó tại $x = 1$.\\\\\n'
               'Ta có $P(1) = %s$ và $Q(1) = %s$.\\\\\n'
               'Vậy tổng các hệ số của đa thức tích $P(x) \\cdot Q(x)$ bằng $P(1) \\cdot Q(1) = (%s) \\cdot (%s) = %s$.\n'
               '\\end{enumEX}'
               % (fmt_poly([(a3, 3)]), b0, fmt_poly([(a2, 2)]), fmt_poly([(b1, 1)]), fmt_poly([(a1, 1)]), fmt_poly([(b2, 2)]), c3, c3,
                  fmt_poly([(a2, 2)]), b0, fmt_poly([(a1, 1)]), fmt_poly([(b1, 1)]), a0, fmt_poly([(b2, 2)]), c2, c2,
                  p1, q1, p1, q1, sum_c))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
