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

def bt_dang6_p4_b4_c7_ds7(self):
    # Dạng 6: Chứng minh giá trị biểu thức chứa nhiều phép nhân đa thức không phụ thuộc vào biến
    a = random.choice([2, 3, 4])
    b = random.choice([2, 3, 5])
    c = random.choice([1, 2, 3])
    # E(x) = x^2*(x^2 - a*x + b) - x*(x^3 - a*x^2 + (b + c)*x - a*b) + c*x*(x - 1) + (c - a*b)*x + k
    # Đơn giản mà hay: (x + a)*(x^2 - b*x + c) - (x - b)*(x^2 + a*x + c) + k
    # Tích 1: x^3 + (a-b)x^2 + (c - ab)x + ac
    # Tích 2: x^3 + (a-b)x^2 + (c - ab)x - bc
    # Hiệu + k = (a + b)*c + k -> đẹp tuyệt đối!
    while a == b:
        b = random.choice([2, 3, 4, 5])
    k = random.choice([5, 7, 10])
    p1 = {1: 1, 0: a}; q1 = {2: 1, 1: -b, 0: c}
    p2 = {1: 1, 0: -b}; q2 = {2: 1, 1: a, 0: c}
    exp1 = mul_poly_dicts(p1, q1)
    exp2 = mul_poly_dicts(p2, q2)
    ans = (a + b) * c + k

    noidungcauhoi = ('Chứng minh rằng giá trị của biểu thức $M(x) = (%s)(%s) - (%s)(%s) + %s$ không phụ thuộc vào giá trị của biến $x$.'
                     % (fmt_poly(p1), fmt_poly(q1), fmt_poly(p2), fmt_poly(q2), k))

    loigiai = ('Ta thực hiện khai triển từng tích:\\\\\n'
               '- $(%s)(%s) = %s$.\\\\\n'
               '- $(%s)(%s) = %s$.\\\\\n'
               'Thay vào biểu thức $M(x)$ và thu gọn:\\\\\n'
               '$M(x) = (%s) - (%s) + %s = %s + %s + %s = %s$.\\\\\n'
               'Vì kết quả bằng hằng số $%s$ nên giá trị của biểu thức $M(x)$ không phụ thuộc vào giá trị của biến $x$.'
               % (fmt_poly(p1), fmt_poly(q1), fmt_poly(exp1),
                  fmt_poly(p2), fmt_poly(q2), fmt_poly(exp2),
                  fmt_poly(exp1), fmt_poly(exp2), k, a * c, b * c, k, ans, ans))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
