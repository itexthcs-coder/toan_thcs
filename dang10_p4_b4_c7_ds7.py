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

def bt_dang10_p4_b4_c7_ds7(self):
    # Dạng 10: Đồng nhất hệ số của đẳng thức tích đa thức để tìm a, b, c và tính giá trị tại điểm cho trước
    a_val = random.choice([-4, -3, -2, 2, 3, 4])
    b_val = random.choice([-5, -3, 3, 5])
    c_val = random.choice([2, 3, 4])
    d_val = random.choice([-3, -2, 2, 3])
    p = {2: 1, 1: a_val, 0: b_val}
    q = {1: c_val, 0: d_val}
    prod = mul_poly_dicts(p, q)
    x0 = random.choice([-1, 1, 2])
    val_x0 = eval_poly(prod, x0)

    noidungcauhoi = ('Tìm các hệ số $a, b, c$ biết rằng đẳng thức $(x^2 + ax + b)(cx + %s) = %s$ đúng với mọi giá trị của $x$. Từ đó tính giá trị của đa thức $P(x) = x^2 + ax + b$ tại $x = %s$.'
                     % (d_val, fmt_poly(prod), x0))

    loigiai = ('Khai triển vế trái:\\\\\n'
               '$(x^2 + ax + b)(cx + %s) = cx^3 + (ac + %s)x^2 + (%sa + bc)x + %sb$.\\\\\n'
               'Đồng nhất hệ số các hạng tử cùng bậc với đa thức $%s$:\\\\\n'
               '- Hệ số của $x^3$: $c = %s$.\\\\\n'
               '- Hệ số của $x^2$: $ac + (%s) = %s \\Rightarrow %sa = %s \\Rightarrow a = %s$.\\\\\n'
               '- Hệ số tự do: $(%s)b = %s \\Rightarrow b = %s$.\\\\\n'
               'Thử lại với hệ số của $x$: $(%s) \\cdot (%s) + (%s) \\cdot %s = %s$ (thỏa mãn).\\\\\n'
               'Vậy $a = %s$, $b = %s$, $c = %s$, đa thức $P(x) = %s$.\\\\\n'
               'Tại $x = %s$, giá trị của $P(x)$ là $P(%s) = %s$.'
               % (d_val, d_val, d_val, d_val, fmt_poly(prod),
                  c_val, d_val, prod.get(2, 0), c_val, prod.get(2, 0) - d_val, a_val,
                  d_val, prod.get(0, 0), b_val,
                  d_val, a_val, b_val, c_val, prod.get(1, 0),
                  a_val, b_val, c_val, fmt_poly(p), x0, x0, eval_poly(p, x0)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
