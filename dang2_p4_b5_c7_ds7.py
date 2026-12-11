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

def bt_dang2_p4_b5_c7_ds7(self):
    # Dạng 2: Chia đa thức cho đơn thức hệ số thập phân, phân số và biện luận điều kiện chia hết theo n
    configs = [
        ({5: Decimal('0.5'), 3: Decimal('3.2'), 2: Decimal('-2')}, Decimal('0.25'), 2),
        ({5: Decimal('-1.2'), 4: Decimal('3.6'), 2: Decimal('2.4')}, Decimal('0.6'), 2),
        ({6: Decimal('-1.5'), 4: Decimal('4.5'), 3: Decimal('-3')}, Decimal('1.5'), 3),
    ]
    p1_dict, d1_c, min_deg = random.choice(configs)
    q_ok = {k - min_deg: (v / d1_c) for k, v in p1_dict.items()}

    d_frac_c = random.choice([2, 3])
    f5 = d_frac_c * random.choice([-2, 2, 3])
    f4 = random.choice([i for i in range(-7, 8) if i != 0 and i % d_frac_c != 0])
    f3 = d_frac_c * random.choice([-2, 2, 3])
    p2_dict = {5: f5, 4: f4, 3: f3}
    q2_dict = {k - 3: Fraction(v, d_frac_c) for k, v in p2_dict.items()}

    noidungcauhoi = ('Thực hiện các yêu cầu sau:\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Thực hiện phép chia $(%s) : %sx^n$ trong hai trường hợp: $n = %s$ và $n = %s$ ($n \\in \\mathbb{N}$).\n'
                     '\\item Thực hiện phép chia $(%s) : %sx^3$.\n'
                     '\\end{enumEX}'
                     % (fmt_poly(p1_dict), fmt_num(d1_c), min_deg, min_deg + 1,
                        fmt_poly(p2_dict), d_frac_c))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item - Khi $n = %s$: mọi hạng tử của đa thức bị chia đều có bậc $\\ge %s$ nên phép chia là phép chia hết:\\\\\n'
               '$(%s) : %sx^%s = %s$.\\\\\n'
               '- Khi $n = %s$: hạng tử cuối có bậc $%s < %s$ nên đa thức không chia hết cho $%sx^%s$.\n'
               '\\item Chia từng hạng tử của đa thức cho đơn thức $%sx^3$:\\\\\n'
               '$(%s) : %sx^3 = %s$.\n'
               '\\end{enumEX}'
               % (min_deg, min_deg, fmt_poly(p1_dict), fmt_num(d1_c), min_deg, fmt_poly(q_ok),
                  min_deg + 1, min_deg, min_deg + 1, fmt_num(d1_c), min_deg + 1,
                  d_frac_c, fmt_poly(p2_dict), d_frac_c, fmt_poly(q2_dict)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
