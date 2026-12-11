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

def bt_dang4_p4_b5_c7_ds7(self):
    # Dạng 4: Rút gọn biểu thức kết hợp chia đa thức cho đơn thức và phép nhân, tính giá trị và tìm x
    c1 = random.choice([2, 3])
    q1_1 = random.choice([2, 3, 4])
    q1_0 = random.choice([-4, -2, 2, 4])
    c2 = random.choice([2, 3])
    q2_3 = random.choice([1, 2])
    q2_0 = random.choice([-3, -2, 2, 3])
    h3 = random.choice([i for i in [-3, -2, 2, 3] if i != q1_1])

    t1_num = mul_poly_dicts({2: c1}, {1: q1_1, 0: q1_0})
    t2_num = mul_poly_dicts({1: c2}, {3: q2_3, 0: q2_0})
    p_res = add_poly_dicts(add_poly_dicts({1: q1_1, 0: q1_0}, {3: q2_3, 0: q2_0}, sign=1),
                           mul_poly_dicts({1: 1}, {2: q2_3, 0: h3}), sign=-1)
    x0 = Fraction(-1, 2)
    val_x0 = eval_poly({d: Fraction(v) for d, v in p_res.items()}, x0)
    x_ans = random.choice([2, 3, 4])
    k_target = eval_poly(p_res, x_ans)

    expr_tex = '(%s) : %sx^2 + (%s) : %sx - x(%s)' % (fmt_poly(t1_num), c1, fmt_poly(t2_num), c2, fmt_poly({2: q2_3, 0: h3}))
    noidungcauhoi = ('Cho biểu thức $P(x) = %s$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Rút gọn biểu thức $P(x)$.\n'
                     '\\item Tính giá trị của $P(x)$ tại $x = -\\dfrac{1}{2}$.\n'
                     '\\item Tìm giá trị của $x$ sao cho $P(x) = %s$.\n'
                     '\\end{enumEX}' % (expr_tex, k_target))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Thực hiện các phép chia và phép nhân trước rồi thu gọn:\\\\\n'
               '$P(x) = (%s) + (%s) - (%s) = %s$.\n'
               '\\item Thay $x = -\\dfrac{1}{2}$ vào $P(x)$ thu gọn, ta được $P\\left(-\\dfrac{1}{2}\\right) = %s$.\n'
               '\\item Để $P(x) = %s$, ta có $%s = %s \\Leftrightarrow %s = %s \\Leftrightarrow x = %s$.\n'
               '\\end{enumEX}'
               % (fmt_poly({1: q1_1, 0: q1_0}), fmt_poly({3: q2_3, 0: q2_0}),
                  fmt_poly(mul_poly_dicts({1: 1}, {2: q2_3, 0: h3})), fmt_poly(p_res),
                  fmt_num(val_x0), k_target, fmt_poly(p_res), k_target,
                  fmt_poly([(p_res[1], 1)]), k_target - p_res.get(0, 0), x_ans))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
