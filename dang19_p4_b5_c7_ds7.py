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

def bt_dang19_p4_b5_c7_ds7(self):
    # Dạng 19: Ứng dụng Logistics - Chia đa thức có dư tìm số xe tải cần điều động và lượng hàng dư
    b1 = random.choice([2, 3])
    b0 = random.choice([4, 5])
    q2 = random.choice([1, 2])
    q1 = random.choice([2, 3])
    q0 = random.choice([1, 2])
    r0 = random.choice([3, 5, 7])
    b_dict = {1: b1, 0: b0}
    q_dict = {2: q2, 1: q1, 0: q0}
    a_dict = add_poly_dicts(mul_poly_dicts(b_dict, q_dict), {0: r0}, sign=1)
    x0 = random.choice([3, 4])
    q_x0 = eval_poly(q_dict, x0)
    b_x0 = eval_poly(b_dict, x0)
    a_x0 = eval_poly(a_dict, x0)

    noidungcauhoi = ('Một kho hàng cần vận chuyển tổng cộng $A(x) = (%s)$ tấn hàng bằng các xe tải có cùng tải trọng mỗi xe là $B(x) = (%s)$ tấn ($x \\in \\mathbb{N}^*$).\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Thực hiện phép chia $A(x)$ cho $B(x)$ và viết dưới dạng $A(x) = B(x) \\cdot Q(x) + R$.\n'
                     '\\item Khi $x = %s$, cần điều động ít nhất bao nhiêu xe tải cùng loại để chở hết toàn bộ số hàng trong kho (coi mỗi xe chỉ chở tối đa đúng tải trọng $B(x)$ tấn)?\n'
                     '\\end{enumEX}' % (fmt_poly(a_dict), fmt_poly(b_dict), x0))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Đặt tính chia $A(x)$ cho $B(x)$, ta được thương $Q(x) = %s$ và dư $R = %s$.\\\\\n'
               'Suy ra $A(x) = (%s)(%s) + %s$.\n'
               '\\item Khi $x = %s$: tải trọng mỗi xe là $B(%s) = %s$ tấn, tổng lượng hàng là $A(%s) = %s$ tấn.\\\\\n'
               'Ta có $Q(%s) = %s$ và còn dư $%s$ tấn hàng ($0 < %s < %s$).\\\\\n'
               'Vậy cần ít nhất $%s + 1 = %s$ xe tải để chở hết toàn bộ lượng hàng.\n'
               '\\end{enumEX}'
               % (fmt_poly(q_dict), r0, fmt_poly(b_dict), fmt_poly(q_dict), r0,
                  x0, x0, b_x0, x0, a_x0, x0, q_x0, r0, r0, b_x0, q_x0, q_x0 + 1))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
