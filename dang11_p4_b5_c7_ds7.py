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

def bt_dang11_p4_b5_c7_ds7(self):
    # Dạng 11: Tìm hệ số a, b để đa thức bậc ba chia hết cho đa thức bậc hai x^2 + cx + d
    c = random.choice([-2, 2, 3])
    d = random.choice([-3, -2, 2, 3])
    q1 = random.choice([2, 3])
    q0 = random.choice([-3, -2, 2, 3])
    b_dict = {2: 1, 1: c, 0: d}
    q_dict = {1: q1, 0: q0}
    p_dict = mul_poly_dicts(b_dict, q_dict)
    # Ẩn hệ số bậc 1 (a) và bậc 0 (b): p_dict[3]*x^3 + p_dict[2]*x^2 + ax + b
    while p_dict.get(2, 0) == 0:
        q0 += 1
        q_dict[0] = q0
        p_dict = mul_poly_dicts(b_dict, q_dict)
    a_ans = p_dict.get(1, 0)
    b_ans = p_dict.get(0, 0)
    p_sym = fmt_poly({3: p_dict[3], 2: p_dict[2]}) + ' + ax + b'

    noidungcauhoi = ('Tìm các hệ số $a, b$ để đa thức $P(x) = %s$ chia hết cho đa thức $Q(x) = %s$.'
                     % (p_sym, fmt_poly(b_dict)))

    # Đặt tính chia từng bước:
    # P(x) - q1*x*Q(x) = (p2 - q1*c)x^2 + (a - q1*d)x + b = q0*x^2 + ...
    # Tiếp tục trừ q0*Q(x): (a - q1*d - q0*c)x + (b - q0*d)
    loigiai = ('Đặt tính chia $P(x)$ cho $Q(x) = %s$:\\\\\n'
               '- Chia $%sx^3$ cho $x^2$ được $%sx$. Lấy $P(x)$ trừ $%sx \\cdot (%s)$ được dư thứ nhất là $%sx^2 + (a - (%s))x + b$.\\\\\n'
               '- Chia $%sx^2$ cho $x^2$ được $%s$. Trừ tiếp $%s \\cdot (%s)$ được dư cuối cùng là:\\\\\n'
               '$R(x) = [a - (%s)]x + [b - (%s)]$.\\\\\n'
               'Để phép chia là phép chia hết thì $R(x) = 0$ với mọi $x$, suy ra:\\\\\n'
               '$a - (%s) = 0 \\Rightarrow a = %s$ và $b - (%s) = 0 \\Rightarrow b = %s$.'
               % (fmt_poly(b_dict), p_dict[3], q1, q1, fmt_poly(b_dict), q0, q1 * d,
                  q0, q0, fmt_factor(str(q0)), fmt_poly(b_dict),
                  a_ans, b_ans, a_ans, a_ans, b_ans, b_ans))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
