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

def bt_dang5_p4_b4_c7_ds7(self):
    # Dạng 5: Vận dụng quan hệ đổi dấu và tính chất phân phối để rút gọn nhanh biểu thức tích
    a = random.choice([2, 3, 4])
    b2 = random.choice([1, 2])
    b1 = random.choice([-4, -3, -2, 2, 3, 4])
    b0 = random.choice([-5, -3, 3, 5])
    c1 = random.choice([1, 2])
    c0 = random.choice([-3, -2, 2, 3])

    fac = {1: 1, 0: -a}
    p = {2: b2, 1: b1, 0: b0}
    q_inner = {1: c1, 0: c0}
    qx = mul_poly_dicts({1: 1}, q_inner)
    r_poly = mul_poly_dicts(fac, p)
    s_poly = {d: -c for d, c in r_poly.items()}
    diff_pq = add_poly_dicts(p, qx, sign=-1)
    t_poly = mul_poly_dicts(fac, diff_pq)

    noidungcauhoi = ('Thực hiện các yêu cầu sau:\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Tính tích $(%s)(x - %s)$, từ đó suy ra kết quả phép nhân $(%s)(%s - x)$.\n'
                     '\\item Vận dụng tính chất phân phối để rút gọn biểu thức $H(x) = (x - %s)(%s) + (%s - x)x(%s)$.\n'
                     '\\end{enumEX}'
                     % (fmt_poly(p), a, fmt_poly(p), a, a, fmt_poly(p), a, fmt_poly(q_inner)))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Ta có: $(%s)(x - %s) = %s$.\\\\\n'
               'Vì $(%s - x) = -(x - %s)$ nên $(%s)(%s - x) = -(%s) = %s$.\n'
               '\\item Đổi dấu thừa số $(%s - x) = -(x - %s)$ rồi đặt $(x - %s)$ làm nhân tử chung:\\\\\n'
               '$H(x) = (x - %s)(%s) - (x - %s)x(%s)$\\\\\n'
               '$= (x - %s)[(%s) - (%s)] = (x - %s)(%s) = %s$.\n'
               '\\end{enumEX}'
               % (fmt_poly(p), a, fmt_poly(r_poly),
                  a, a, fmt_poly(p), a, fmt_poly(r_poly), fmt_poly(s_poly),
                  a, a, a, a, fmt_poly(p), a, fmt_poly(q_inner),
                  a, fmt_poly(p), fmt_poly(qx), a, fmt_poly(diff_pq), fmt_poly(t_poly)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
