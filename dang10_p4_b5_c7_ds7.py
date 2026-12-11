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

def bt_dang10_p4_b5_c7_ds7(self):
    # Dạng 10: Đặt tính chia tìm tham số m để đa thức bậc ba chia hết cho (x - a) và tìm các nghiệm còn lại
    a = random.choice([2, 3])
    r2 = random.choice([-3, -2, -1])
    r3 = random.choice([4, 5])
    # Q(x) = (x - r2)*(x - r3) = x^2 - (r2 + r3)*x + r2*r3
    q_dict = mul_poly_dicts({1: 1, 0: -r2}, {1: 1, 0: -r3})
    p_full = mul_poly_dicts({1: 1, 0: -a}, q_dict)
    m_ans = -p_full[0] # dạng ... - m => m = -p_full[0] = a*r2*r3
    p_sym = fmt_poly({3: p_full[3], 2: p_full[2], 1: p_full[1]}) + ' - m'

    noidungcauhoi = ('Cho đa thức $P(x) = %s$ (với $m$ là tham số).\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Thực hiện phép chia $P(x)$ cho đa thức $x - %s$, từ đó tìm $m$ để $P(x)$ chia hết cho $x - %s$.\n'
                     '\\item Với giá trị $m$ vừa tìm được, hãy tìm tất cả các nghiệm của đa thức $P(x)$.\n'
                     '\\end{enumEX}' % (p_sym, a, a))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Đặt tính chia $P(x) = %s$ cho $x - %s$, ta được thương là $Q(x) = %s$ và số dư là $%s - m$.\\\\\n'
               'Để $P(x)$ chia hết cho $x - %s$ thì $%s - m = 0 \\Leftrightarrow m = %s$.\n'
               '\\item Với $m = %s$, ta có $P(x) = (x - %s)(%s) = (x - %s)(%s)(%s)$.\\\\\n'
               'Cho $P(x) = 0$ ta tìm được các nghiệm của $P(x)$ là $x \\in \\{%s; %s; %s\\}$.\n'
               '\\end{enumEX}'
               % (p_sym, a, fmt_poly(q_dict), m_ans, a, m_ans, m_ans,
                  m_ans, a, fmt_poly(q_dict), a, fmt_poly({1: 1, 0: -r2}), fmt_poly({1: 1, 0: -r3}),
                  r2, a, r3))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
