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

def bt_dang17_p4_b5_c7_ds7(self):
    # Dạng 17: Ứng dụng Hình học phẳng - Chia đa thức diện tích tìm cạnh còn lại và tính theo chu vi (TikZ)
    e1 = random.choice([2, 3])
    e0 = random.choice([1, 2])
    l2 = random.choice([1, 2])
    l1 = random.choice([2, 3])
    l0 = random.choice([3, 4])
    w_dict = {1: e1, 0: e0}
    l_dict = {2: l2, 1: l1, 0: l0}
    s_dict = mul_poly_dicts(w_dict, l_dict)
    perim_dict = mul_poly_dicts({0: 2}, add_poly_dicts(w_dict, l_dict, sign=1))
    x0 = random.choice([2, 3])
    p_val = eval_poly(perim_dict, x0)
    s_val = eval_poly(s_dict, x0)

    tikz_str = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (6,3);\n'
        '\\node at (3,1.5) {$S(x) = %s$};\n'
        '\\node[left] at (0,1.5) {$%s$};\n'
        '\\node[below] at (3,0) {Chiều dài $L(x)$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (fmt_poly(s_dict), fmt_poly(w_dict))

    noidungcauhoi = ('Một mảnh đất hình chữ nhật có diện tích là $S(x) = (%s)\\text{ m}^2$ và chiều rộng là $(%s)\\text{ m}$ ($x > 0$) như hình vẽ:\n%s\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Dùng phép chia đa thức để tìm đa thức $L(x)$ biểu thị chiều dài của mảnh đất.\n'
                     '\\item Lập đa thức $C(x)$ biểu thị chu vi của mảnh đất và tính chu vi, diện tích khi $x = %s$.\n'
                     '\\end{enumEX}' % (fmt_poly(s_dict), fmt_poly(w_dict), tikz_str, x0))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Đặt tính chia $S(x) = %s$ cho $(%s)$, ta tìm được chiều dài $L(x) = %s\\text{ (m)}$.\n'
               '\\item Chu vi mảnh đất là $C(x) = 2[L(x) + (%s)] = %s\\text{ (m)}$.\\\\\n'
               'Khi $x = %s$, chu vi là $C(%s) = %s\\text{ m}$ và diện tích là $S(%s) = %s\\text{ m}^2$.\n'
               '\\end{enumEX}' % (fmt_poly(s_dict), fmt_poly(w_dict), fmt_poly(l_dict),
                                  fmt_poly(w_dict), fmt_poly(perim_dict), x0, x0, p_val, x0, s_val))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
