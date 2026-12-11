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

def bt_dang12_p4_b5_c7_ds7(self):
    # Dạng 12: Tìm đa thức bậc ba P(x) = x^3 + ax^2 + bx + c khi chia cho (x^2 - 1) dư mx + n và có tổng hệ số bằng S
    q1 = 1
    q0 = random.choice([-3, -2, 2, 3])
    m = random.choice([2, 3, 4])
    n = random.choice([-5, -3, 3, 5])
    # P(x) = (x^2 - 1)*(x + q0) + (m*x + n)
    # P(1) = m + n; P(-1) = -m + n
    p_dict = add_poly_dicts(mul_poly_dicts({2: 1, 0: -1}, {1: q1, 0: q0}), {1: m, 0: n}, sign=1)
    a_ans = p_dict.get(2, 0)
    b_ans = p_dict.get(1, 0)
    c_ans = p_dict.get(0, 0)
    p_sym = 'x^3 + ax^2 + bx ' + (('+ %s' % c_ans) if c_ans > 0 else ('- %s' % abs(c_ans)))

    noidungcauhoi = ('Cho đa thức $P(x) = %s$. Biết khi chia $P(x)$ cho đa thức $x^2 - 1$ ta được thương là $%s$ và đa thức dư là $%s$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Hãy xác định các hệ số $a, b$ của đa thức $P(x)$.\n'
                     '\\item Tính giá trị của $P(x)$ tại $x = 2$.\n'
                     '\\end{enumEX}' % (p_sym, fmt_poly({1: q1, 0: q0}), fmt_poly({1: m, 0: n})))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Từ đẳng thức phép chia có dư $P(x) = (x^2 - 1)(%s) + (%s)$:\\\\\n'
               'Khai triển vế phải ta được $P(x) = %s$.\\\\\n'
               'Đồng nhất hệ số với $P(x) = %s$, ta tìm được $a = %s$ và $b = %s$.\n'
               '\\item Thay $x = 2$ vào $P(x) = %s$, ta được $P(2) = %s$.\n'
               '\\end{enumEX}'
               % (fmt_poly({1: q1, 0: q0}), fmt_poly({1: m, 0: n}), fmt_poly(p_dict),
                  p_sym, a_ans, b_ans, fmt_poly(p_dict), eval_poly(p_dict, 2)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
