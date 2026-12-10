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

def bt_dang1_p4_b4_c7_ds7(self):
    # Dạng 1: Trình bày phép nhân hai đa thức bằng hai cách (hàng ngang và đặt tính cột dọc)
    a3 = random.choice([1, 2])
    a2 = random.choice([-3, -2, 2, 3])
    a1 = random.choice([-3, -2, 1, 2, 3])
    a0 = random.choice([-4, -2, -1, 1, 2, 4])
    b1 = random.choice([2, 3])
    b0 = random.choice([-3, -2, 2, 3])

    p = {3: a3, 2: a2, 1: a1, 0: a0}
    q = {1: b1, 0: b0}
    row1 = mul_poly_dicts({0: b0}, p)
    row2 = mul_poly_dicts({1: b1}, p)
    res = mul_poly_dicts(p, q)

    def cell_term(d_dict, deg, first_deg):
        c = d_dict.get(deg, 0)
        if c == 0:
            return ''
        if deg == first_deg:
            return '$%s$' % fmt_poly([(c, deg)])
        s = fmt_poly([(c, deg)])
        return ('$%s$' % s) if s.startswith('-') else ('$+ %s$' % s)

    tab_tex = (
        '\\begin{center}\n'
        '\\begin{tabular}{rrrrrr}\n'
        ' & & $%s$ & %s & %s & %s \\\\ \n'
        '$\\times$ & & & & $%s$ & %s \\\\ \n'
        '\\hline\n'
        ' & & %s & %s & %s & %s \\\\ \n'
        '$+$ & $%s$ & %s & %s & %s & \\\\ \n'
        '\\hline\n'
        ' & $%s$ & %s & %s & %s & %s \n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % (
        fmt_poly([(a3, 3)]), cell_term(p, 2, 3), cell_term(p, 1, 3), cell_term(p, 0, 3),
        fmt_poly([(b1, 1)]), cell_term(q, 0, 1),
        cell_term(row1, 3, 3), cell_term(row1, 2, 3), cell_term(row1, 1, 3), cell_term(row1, 0, 3),
        fmt_poly([(row2[4], 4)]), cell_term(row2, 3, 4), cell_term(row2, 2, 4), cell_term(row2, 1, 4),
        fmt_poly([(res[4], 4)]), cell_term(res, 3, 4), cell_term(res, 2, 4), cell_term(res, 1, 4), cell_term(res, 0, 4)
    )

    p_tex = fmt_poly(p)
    q_tex = fmt_poly(q)
    r1_tex = fmt_poly(row1)
    r2_tex = fmt_poly(row2)
    res_tex = fmt_poly(res)

    noidungcauhoi = ('Thực hiện phép nhân đa thức $(%s)(%s)$ bằng hai cách:\\\\\n'
                     '- Cách 1: Áp dụng quy tắc nhân đa thức theo hàng ngang.\\\\\n'
                     '- Cách 2: Đặt tính nhân theo cột dọc.' % (p_tex, q_tex))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item \\textbf{Cách 1 (Nhân theo hàng ngang):}\\\\\n'
               '$(%s)(%s) = %s \\cdot (%s) %s \\cdot (%s)$\\\\\n'
               '$= (%s) + (%s) = %s$.\n'
               '\\item \\textbf{Cách 2 (Đặt tính nhân theo cột dọc):}\n%s\n'
               'Vậy $(%s)(%s) = %s$.\n'
               '\\end{enumEX}'
               % (p_tex, q_tex, fmt_poly([(b1, 1)]), p_tex, ('+ %s' % b0) if b0 > 0 else ('- %s' % abs(b0)), p_tex,
                  r2_tex, r1_tex, res_tex, tab_tex, p_tex, q_tex, res_tex))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
