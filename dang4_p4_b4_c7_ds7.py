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

def bt_dang4_p4_b4_c7_ds7(self):
    # Dạng 4: Nhân hai đa thức khuyết bậc và kiểm tra nghiệm của đa thức tích
    r_root = random.choice([-1, 1])
    # Chọn P(x) sao cho P(r_root) = 0, ví dụ a3*r^3 + a2*r^2 + a1*r + a0 = 0
    a3 = random.choice([2, 3, 5])
    a2 = random.choice([-3, -2, 2, 3])
    a1 = random.choice([-4, -2, 2, 4])
    a0 = -(a3 * (r_root**3) + a2 * (r_root**2) + a1 * r_root)
    while a0 == 0:
        a1 += 1
        a0 = -(a3 * (r_root**3) + a2 * (r_root**2) + a1 * r_root)

    b2 = random.choice([1, 2])
    b1 = random.choice([-3, -2, 2, 3])
    b0 = random.choice([-5, -3, 3, 5])

    p = {3: a3, 2: a2, 1: a1, 0: a0}
    q = {2: b2, 1: b1, 0: b0}
    res = mul_poly_dicts(p, q)

    noidungcauhoi = ('Cho hai đa thức $P(x) = %s$ và $Q(x) = %s$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Tính đa thức tích $M(x) = P(x) \\cdot Q(x)$ và sắp xếp theo lũy thừa giảm của biến.\n'
                     '\\item Chứng minh rằng $x = %s$ là nghiệm của đa thức $M(x)$.\n'
                     '\\end{enumEX}' % (fmt_poly(p), fmt_poly(q), r_root))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Thực hiện nhân từng hạng tử của $Q(x)$ với $P(x)$ rồi nhóm các hạng tử đồng dạng:\\\\\n'
               '$M(x) = (%s)(%s) = %s$.\n'
               '\\item Thay $x = %s$ vào $M(x)$ (hoặc tính $P(%s) \\cdot Q(%s)$), ta có:\\\\\n'
               '$P(%s) = %s = 0$, suy ra $M(%s) = P(%s) \\cdot Q(%s) = 0 \\cdot (%s) = 0$.\\\\\n'
               'Vậy $x = %s$ là nghiệm của đa thức $M(x)$.\n'
               '\\end{enumEX}'
               % (fmt_poly(p), fmt_poly(q), fmt_poly(res), r_root, r_root, r_root,
                  r_root, '+'.join(['(%s)' % (c * (r_root**d)) for d, c in sorted(p.items(), key=lambda kv: -kv[0])]),
                  r_root, r_root, r_root, eval_poly(q, r_root), r_root))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
