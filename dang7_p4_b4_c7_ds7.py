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

def bt_dang7_p4_b4_c7_ds7(self):
    # Dạng 7: Tìm x từ các đẳng thức chứa phép nhân đa thức (triệt tiêu bậc cao)
    while True:
        a1 = random.choice([2, 3]); b1 = random.choice([-3, -2, 2, 3])
        c1 = random.choice([1, 2]); d1 = random.choice([-4, -3, 2, 4])
        e1 = random.choice([-4, -2, 2, 4]); f1 = random.choice([-3, -1, 1, 3])
        cx1 = (a1 * d1 + b1 * c1) - (a1 * f1 + c1 * e1)
        if cx1 != 0 and b1 != e1:
            break
    x1_ans = random.choice([-3, -2, -1, 2, 3, 4])
    rhs1 = cx1 * x1_ans + (b1 * d1 - e1 * f1)
    p1a = {1: a1, 0: b1}; q1a = {1: c1, 0: d1}
    p1b = {1: a1, 0: e1}; q1b = {1: c1, 0: f1}
    exp1a = mul_poly_dicts(p1a, q1a)
    exp1b = mul_poly_dicts(p1b, q1b)
    lin1 = add_poly_dicts(exp1a, exp1b, sign=-1)

    while True:
        u = random.choice([2, 3, 4])
        v = random.choice([2, 3, 5])
        w = random.choice([1, 2, 3])
        # (x + u)*(x^2 - v*x + w) - x*(x^2 + (u - v)*x - 2) = k
        cx2 = w + u * (-v) + 2 # x*(w - uv) + uv? wait:
        # (x + u)(x^2 - v*x + w) = x^3 + (u-v)x^2 + (w - uv)x + uw
        # x*(x^2 + (u-v)x - 2) = x^3 + (u-v)x^2 - 2x
        # diff = (w - uv + 2)x + uw
        c_x2 = w - u * v + 2
        if c_x2 != 0:
            break
    x2_ans = random.choice([-4, -2, 2, 3, 5])
    rhs2 = c_x2 * x2_ans + u * w
    p2a = {1: 1, 0: u}; q2a = {2: 1, 1: -v, 0: w}
    q2b = {2: 1, 1: u - v, 0: -2}
    exp2a = mul_poly_dicts(p2a, q2a)
    exp2b = mul_poly_dicts({1: 1}, q2b)
    lin2 = add_poly_dicts(exp2a, exp2b, sign=-1)

    noidungcauhoi = ('Tìm $x$, biết:\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item $(%s)(%s) - (%s)(%s) = %s$.\n'
                     '\\item $(%s)(%s) - x(%s) = %s$.\n'
                     '\\end{enumEX}'
                     % (fmt_poly(p1a), fmt_poly(q1a), fmt_poly(p1b), fmt_poly(q1b), rhs1,
                        fmt_poly(p2a), fmt_poly(q2a), fmt_poly(q2b), rhs2))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item $(%s) - (%s) = %s \\Leftrightarrow %s = %s \\Leftrightarrow %s = %s \\Leftrightarrow x = %s$.\n'
               '\\item $(%s) - (%s) = %s \\Leftrightarrow %s = %s \\Leftrightarrow %s = %s \\Leftrightarrow x = %s$.\n'
               '\\end{enumEX}'
               % (fmt_poly(exp1a), fmt_poly(exp1b), rhs1, fmt_poly(lin1), rhs1,
                  fmt_poly([(cx1, 1)]), rhs1 - (b1 * d1 - e1 * f1), x1_ans,
                  fmt_poly(exp2a), fmt_poly(exp2b), rhs2, fmt_poly(lin2), rhs2,
                  fmt_poly([(c_x2, 1)]), rhs2 - u * w, x2_ans))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
