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

def bt_dang13_p4_b5_c7_ds7(self):
    # Dạng 13: Chứng minh mối liên hệ giữa phép chia hết và nghiệm của đa thức (Bài 7.43 & 7.45)
    a = random.choice([2, 3, 5])
    c = random.choice([-5, -3, 3, 5])
    while abs(c) == a:
        c = random.choice([-7, 7])
    b = -(a + c)
    f_dict = {2: a, 1: b, 0: c}
    q_dict = {1: a, 0: -c}
    k_div = random.choice([2, 3, 4])

    noidungcauhoi = ('Thực hiện các yêu cầu sau:\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Cho đa thức $P(x)$. Giải thích tại sao nếu có đa thức $Q(x)$ sao cho $P(x) = (x - %s) \\cdot Q(x)$ (tức là $P(x)$ chia hết cho $x - %s$) thì $x = %s$ là một nghiệm của $P(x)$.\n'
                     '\\item Cho đa thức bậc hai $F(x) = ax^2 + bx + c$ ($a \\neq 0$) có $a + b + c = 0$. Chứng minh $x = 1$ là một nghiệm của $F(x)$. Áp dụng để tìm tất cả các nghiệm của đa thức $%s$.\n'
                     '\\end{enumEX}' % (k_div, k_div, k_div, fmt_poly(f_dict)))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Thay $x = %s$ vào $P(x) = (x - %s) \\cdot Q(x)$, ta có:\\\\\n'
               '$P(%s) = (%s - %s) \\cdot Q(%s) = 0 \\cdot Q(%s) = 0$. Vậy $x = %s$ là một nghiệm của $P(x)$.\n'
               '\\item Thay $x = 1$ vào $F(x)$: $F(1) = a \\cdot 1^2 + b \\cdot 1 + c = a + b + c = 0$, suy ra $x = 1$ là một nghiệm của $F(x)$.\\\\\n'
               'Áp dụng cho $%s$: ta có $%s + (%s) + (%s) = 0$ nên $x = 1$ là một nghiệm.\\\\\n'
               'Chia $%s$ cho $(x - 1)$ ta được thương $(%s)$, tức là $%s = (x - 1)(%s)$.\\\\\n'
               'Cho đa thức bằng $0$ ta tìm được hai nghiệm là $x = 1$ và $x = %s$.\n'
               '\\end{enumEX}'
               % (k_div, k_div, k_div, k_div, k_div, k_div, k_div, k_div,
                  fmt_poly(f_dict), a, b, c,
                  fmt_poly(f_dict), fmt_poly(q_dict), fmt_poly(f_dict), fmt_poly(q_dict), fmt_num(Fraction(c, a))))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
