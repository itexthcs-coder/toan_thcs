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

def bt_dang16_p4_b5_c7_ds7(self):
    # Dạng 16: Ứng dụng Hình học không gian - Thể tích, diện tích toàn phần hình hộp chữ nhật (Ví dụ 1 + TikZ)
    a = random.choice([1, 2])
    b = random.choice([3, 4])
    base_dict = mul_poly_dicts({1: 1, 0: a}, {1: 1, 0: b})
    vol_dict = mul_poly_dicts({1: 1}, base_dict)
    s_tp = add_poly_dicts(add_poly_dicts(mul_poly_dicts({1: 2}, {1: 1, 0: a}),
                                         mul_poly_dicts({0: 2}, base_dict), sign=1),
                          mul_poly_dicts({1: 2}, {1: 1, 0: b}), sign=1)
    x0 = random.choice([3, 4, 5])
    v_val = eval_poly(vol_dict, x0)
    s_val = eval_poly(s_tp, x0)

    tikz_str = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0); \\coordinate (B) at (4,0); \\coordinate (C) at (5.2,1.1); \\coordinate (D) at (1.2,1.1);\n'
        '\\coordinate (A1) at (0,2.2); \\coordinate (B1) at (4,2.2); \\coordinate (C1) at (5.2,3.3); \\coordinate (D1) at (1.2,3.3);\n'
        '\\draw[line width=1pt] (A)--(B)--(B1)--(A1)--cycle (B)--(C)--(C1)--(B1) (A1)--(D1)--(C1);\n'
        '\\draw[line width=1pt, dashed] (A)--(D)--(C) (D)--(D1);\n'
        '\\node[below] at (2,0) {$x + %s$};\n'
        '\\node[below right] at (4.6,0.55) {$x$};\n'
        '\\node[left] at (0,1.1) {$h(x)$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % a

    noidungcauhoi = ('Một hình hộp chữ nhật có thể tích biểu thị bởi đa thức $V(x) = %s\\text{ (cm}^3\\text{)}$ ($x > 0$), hai kích thước mặt đáy là $x\\text{ cm}$ và $(x + %s)\\text{ cm}$ như hình vẽ:\n%s\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Dùng phép chia đa thức để tìm đa thức biểu thị chiều cao $h(x)$ của hình hộp chữ nhật.\n'
                     '\\item Lập đa thức $S_{\\text{tp}}(x)$ biểu thị diện tích toàn phần của hình hộp chữ nhật và tính $S_{\\text{tp}}(%s)$.\n'
                     '\\end{enumEX}' % (fmt_poly(vol_dict), a, tikz_str, x0))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Diện tích mặt đáy hình hộp chữ nhật là $S_{\\text{đáy}}(x) = x(x + %s) = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
               'Chia thể tích $V(x)$ cho $S_{\\text{đáy}}(x)$, ta được chiều cao là: $h(x) = (%s) : (%s) = x + %s\\text{ (cm)}$.\n'
               '\\item Diện tích toàn phần của hình hộp chữ nhật là:\\\\\n'
               '$S_{\\text{tp}}(x) = 2[x(x + %s) + (x + %s)(x + %s) + x(x + %s)] = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
               'Khi $x = %s$, diện tích toàn phần là $S_{\\text{tp}}(%s) = %s\\text{ cm}^2$.\n'
               '\\end{enumEX}'
               % (a, fmt_poly(mul_poly_dicts({1: 1}, {1: 1, 0: a})),
                  fmt_poly(vol_dict), fmt_poly(mul_poly_dicts({1: 1}, {1: 1, 0: a})), b,
                  a, a, b, b, fmt_poly(s_tp), x0, x0, s_val))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
