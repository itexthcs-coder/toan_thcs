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

def bt_dang6_p4_b5_c7_ds7(self):
    # Dạng 6: Bài toán tổng hợp tìm đa thức P thỏa A = (x + k).P và kiểm tra phép chia cho (x^2 + 1) (Bài 7.44)
    k = random.choice([1, -1, 2])
    p3 = 1
    p2 = random.choice([-2, 1, 2])
    p1 = random.choice([-2, 1, 2])
    p0 = random.choice([-3, -2, 2, 3])
    p_dict = {3: p3, 2: p2, 1: p1, 0: p0}
    b_dict = {1: 1, 0: k}
    a_dict = mul_poly_dicts(b_dict, p_dict)

    r1 = a_dict.get(1, 0) - a_dict.get(3, 0)
    r0 = a_dict.get(4, 0) - a_dict.get(2, 0) + a_dict.get(0, 0)
    while r1 == 0 and r0 == 0:
        p0 += 1
        p_dict[0] = p0
        a_dict = mul_poly_dicts(b_dict, p_dict)
        r1 = a_dict.get(1, 0) - a_dict.get(3, 0)
        r0 = a_dict.get(4, 0) - a_dict.get(2, 0) + a_dict.get(0, 0)
    r_dict = {d: v for d, v in [(1, r1), (0, r0)] if v != 0}
    q_x2 = {2: a_dict.get(4, 0), 1: a_dict.get(3, 0), 0: a_dict.get(2, 0) - a_dict.get(4, 0)}

    sum_target = {3: 1, 1: 3, 0: 1}
    b_found = add_poly_dicts(sum_target, a_dict, sign=-1)

    noidungcauhoi = ('Cho đa thức $A = %s$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Tìm đa thức $B$ sao cho $A + B = %s$.\n'
                     '\\item Tìm đa thức $P$ sao cho $A = (%s) \\cdot P$.\n'
                     '\\item Có hay không một đa thức $Q$ sao cho $A = (x^2 + 1) \\cdot Q$? Giải thích.\n'
                     '\\end{enumEX}' % (fmt_poly(a_dict), fmt_poly(sum_target), fmt_poly(b_dict)))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item $B = (%s) - (%s) = %s$.\n'
               '\\item Chia đa thức $A$ cho $(%s)$, ta được thương $P = %s$ và dư bằng $0$.\n'
               '\\item Thực hiện phép chia $A$ cho đa thức $x^2 + 1$, ta được thương là $%s$ và đa thức dư là $%s \\neq 0$.\\\\\n'
               'Vì phép chia có dư khác $0$ nên không có đa thức $Q$ nào thỏa mãn $A = (x^2 + 1) \\cdot Q$.\n'
               '\\end{enumEX}' % (fmt_poly(sum_target), fmt_poly(a_dict), fmt_poly(b_found),
                                  fmt_poly(b_dict), fmt_poly(p_dict), fmt_poly(q_x2), fmt_poly(r_dict)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
