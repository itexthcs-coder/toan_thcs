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

def bt_dang1_p4_b5_c7_ds7(self):
    # Dạng 1: Đặt tính chia hết đa thức bậc bốn cho đa thức bậc hai và kiểm tra lại bằng phép nhân
    b2 = random.choice([1, 2])
    b1 = random.choice([-3, -2, 2, 3])
    b0 = random.choice([-3, -2, 2, 3])
    q2 = random.choice([1, 2])
    q1 = random.choice([-3, -2, 2, 3])
    q0 = random.choice([-2, 2, 3])

    b_dict = {2: b2, 1: b1, 0: b0}
    q_dict = {2: q2, 1: q1, 0: q0}
    a_dict = mul_poly_dicts(b_dict, q_dict)

    p1 = mul_poly_dicts({2: q2}, b_dict)
    rem1 = add_poly_dicts(a_dict, p1, sign=-1)
    p2 = mul_poly_dicts({1: q1}, b_dict)
    rem2 = add_poly_dicts(rem1, p2, sign=-1)
    p3 = mul_poly_dicts({0: q0}, b_dict)

    tab_tex = (
        '\\begin{center}\n'
        '\\begin{tabular}{l|l}\n'
        '$%s$ & $%s$ \\\\ \\cline{2-2}\n'
        '$-\\,(%s)$ & $%s$ \\\\ \\cline{1-1}\n'
        '$%s$ & \\\\ \n'
        '$-\\,(%s)$ & \\\\ \\cline{1-1}\n'
        '$%s$ & \\\\ \n'
        '$-\\,(%s)$ & \\\\ \\cline{1-1}\n'
        '$0$ & \n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % (fmt_poly(a_dict), fmt_poly(b_dict), fmt_poly(p1), fmt_poly(q_dict),
         fmt_poly(rem1), fmt_poly(p2), fmt_poly(rem2), fmt_poly(p3))

    noidungcauhoi = ('Cho hai đa thức $A(x) = %s$ và $B(x) = %s$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Thực hiện phép chia $A(x)$ cho $B(x)$ bằng cách đặt tính chia theo cột dọc.\n'
                     '\\item Kiểm tra lại kết quả bằng cách thực hiện phép nhân $B(x) \\cdot Q(x)$.\n'
                     '\\end{enumEX}' % (fmt_poly(a_dict), fmt_poly(b_dict)))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Đặt tính chia theo cột dọc:\n%s\n'
               'Vậy thương của phép chia là $Q(x) = %s$ và dư cuối cùng bằng $0$.\n'
               '\\item Kiểm tra lại bằng phép nhân:\\\\\n'
               '$B(x) \\cdot Q(x) = (%s)(%s) = %s = A(x)$ (đúng với đa thức bị chia).\n'
               '\\end{enumEX}' % (tab_tex, fmt_poly(q_dict), fmt_poly(b_dict), fmt_poly(q_dict), fmt_poly(a_dict)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
