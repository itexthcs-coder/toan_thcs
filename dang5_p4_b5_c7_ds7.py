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

def bt_dang5_p4_b5_c7_ds7(self):
    # Dạng 5: Tìm x từ đẳng thức chứa phép chia đa thức cho đơn thức (bậc nhất và phương trình tích)
    d = random.choice([2, 3])
    a = random.choice([2, 3])
    b = random.choice([3, 4, 5])
    e = random.choice([-3, -2, 2, 3])
    while b == a * e:
        b += 1
    num1 = mul_poly_dicts({1: d}, {2: a, 1: b})
    cx1 = b - a * e
    x1 = random.choice([-3, -2, 2, 3, 4])
    rhs1 = cx1 * x1

    # Câu b): (k*(x - r)*(x + s)) / x? Không, (c_d*x^3 + c_d*(s - r)*x^2 - c_d*r*s*x) : (c_d*x) = 0 <=> x^2 + (s-r)x - r*s = 0?
    # Để phương trình tích lớp 7 dễ giải: (k*x^2*(2x + u)) : k*x^2 - ... hoặc (c_d*(x - r)*(3x + s))?
    # Hay: (2*d*x^3 + d*p*x^2) : (d*x) - (3x^2 + q*x) : x = 0 => (2x^2 + p*x) - (3x + q) = ... không, rút x làm nhân tử chung:
    # (d*a2*x^4 + d*a1*x^3) : (d*x^2) - (x - r) = 0? Không: đặt nhân tử chung (x - r)!
    # (k*x^2*(x - r)) : (k*x) - m*(x - r) = 0 <=> x*(x - r) - m*(x - r) = 0 <=> (x - r)*(x - m) = 0!
    k2 = random.choice([2, 3])
    r_root = random.choice([2, 3, 4])
    m_root = random.choice([-4, -3, -2, -1])
    num2 = mul_poly_dicts({2: k2}, {1: 1, 0: -r_root}) # k2*x^3 - k2*r*x^2

    noidungcauhoi = ('Tìm $x$, biết:\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item $(%s) : %sx - %sx(%s) = %s$.\n'
                     '\\item $(%s) : %sx - (%s) = 0$.\n'
                     '\\end{enumEX}'
                     % (fmt_poly(num1), d, a, fmt_poly({1: 1, 0: e}), rhs1,
                        fmt_poly(num2), k2, fmt_poly(mul_poly_dicts({0: m_root}, {1: 1, 0: -r_root})),))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item $(%sx^2 + %sx) - (%sx^2 %s) = %s \\Leftrightarrow %s = %s \\Leftrightarrow x = %s$.\n'
               '\\item Thực hiện phép chia ta được $x(%s) - (%s)(%s) = 0$ (hoặc biến đổi $(%s) - (%s) = 0$).\\\\\n'
               'Đặt $(%s)$ làm nhân tử chung: $(%s)(%s) = 0 \\Leftrightarrow x = %s$ hoặc $x = %s$.\\\\\n'
               'Vậy $x \\in \\{%s; %s\\}$.\n'
               '\\end{enumEX}'
               % (a, b, a, fmt_poly([(a * e, 1)]), rhs1, fmt_poly([(cx1, 1)]), rhs1, x1,
                  fmt_poly({1: 1, 0: -r_root}), m_root, fmt_poly({1: 1, 0: -r_root}),
                  fmt_poly(mul_poly_dicts({1: 1}, {1: 1, 0: -r_root})),
                  fmt_poly(mul_poly_dicts({0: m_root}, {1: 1, 0: -r_root})),
                  fmt_poly({1: 1, 0: -r_root}), fmt_poly({1: 1, 0: -r_root}),
                  fmt_poly({1: 1, 0: -m_root}), r_root, m_root, m_root, r_root))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
