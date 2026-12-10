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

def bt_dang18_p4_b4_c7_ds7(self):
    # Dạng 18: Ứng dụng Thực tế - Bài toán rào cọc mảnh vườn hình chữ nhật (có TikZ)
    d_step = Decimal('0.2')
    d2 = d_step * d_step # 0.04
    k_diff = random.choice([10, 15, 20])
    x_ans = random.choice([21, 26, 31])
    w_m = d_step * Decimal(x_ans - 1)
    l_m = d_step * Decimal(x_ans + k_diff - 1)
    perim_m = 2 * (w_m + l_m)
    area_m = w_m * l_m
    total_stakes = 4 * x_ans + 2 * k_diff - 4

    s_inner = mul_poly_dicts({1: 1, 0: -1}, {1: 1, 0: k_diff - 1})
    s_dict = mul_poly_dicts({0: d2}, s_inner)

    tikz_str = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (6,3);\n'
        '\\foreach \\px in {0,0.6,1.2,1.8,2.4,3.0,3.6,4.2,4.8,5.4,6.0} {\n'
        '  \\fill (\\px,0) circle (1.5pt);\n'
        '  \\fill (\\px,3) circle (1.5pt);\n'
        '}\n'
        '\\foreach \\py in {0.6,1.2,1.8,2.4} {\n'
        '  \\fill (0,\\py) circle (1.5pt);\n'
        '  \\fill (6,\\py) circle (1.5pt);\n'
        '}\n'
        '\\node[below] at (3,-0.15) {Chiều dài ($x + %s$ cọc)};\n'
        '\\node[left] at (-0.15,1.5) {Rộng ($x$ cọc)};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % k_diff

    noidungcauhoi = ('Người ta dùng các chiếc cọc cắm dọc theo chu vi một mảnh vườn hình chữ nhật sao cho mỗi góc vườn đều có một chiếc cọc và hai cọc liên tiếp cách nhau $0,2\\text{ m}$. Biết số cọc dùng để rào hết một chiều dài nhiều hơn số cọc dùng để rào hết một chiều rộng là $%s$ chiếc. Gọi $x$ là số cọc rào hết một chiều rộng ($x \\ge 2$).\n%s\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Viết đa thức biểu thị chiều rộng, chiều dài và diện tích $S(x)$ của mảnh vườn.\n'
                     '\\item Biết chu vi của mảnh vườn là $%s\\text{ m}$. Hãy tính tổng số cọc đã dùng để rào quanh mảnh vườn và tính diện tích mảnh vườn đó.\n'
                     '\\end{enumEX}' % (k_diff, tikz_str, fmt_num(perim_m)))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Vì hai đầu mỗi cạnh đều có cọc nên:\\\\\n'
               '- Chiều rộng có $x$ cọc, tương ứng với $x - 1$ khoảng, nên chiều rộng là $0,2(x - 1)\\text{ (m)}$.\\\\\n'
               '- Chiều dài có $x + %s$ cọc, tương ứng với $x + %s$ khoảng, nên chiều dài là $0,2(x + %s)\\text{ (m)}$.\\\\\n'
               '- Diện tích mảnh vườn là $S(x) = 0,04(x - 1)(x + %s) = %s\\text{ (m}^2\\text{)}$.\n'
               '\\item Chu vi mảnh vườn là $2 \\cdot [0,2(x - 1) + 0,2(x + %s)] = 0,4(2x + %s) = 0,8x + %s$.\\\\\n'
               'Theo đề bài: $0,8x + %s = %s \\Leftrightarrow 0,8x = %s \\Leftrightarrow x = %s$.\\\\\n'
               'Tổng số cọc cần dùng quanh vườn (trừ $4$ cọc góc bị đếm $2$ lần) là: $2 \\cdot %s + 2 \\cdot %s - 4 = %s$ (chiếc cọc).\\\\\n'
               'Diện tích mảnh vườn khi đó là $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\n'
               '\\end{enumEX}'
               % (k_diff, k_diff - 1, k_diff - 1, k_diff - 1, fmt_poly(s_dict),
                  k_diff - 1, k_diff - 2, fmt_num(Decimal('0.4') * Decimal(k_diff - 2)),
                  fmt_num(Decimal('0.4') * Decimal(k_diff - 2)), fmt_num(perim_m),
                  fmt_num(perim_m - Decimal('0.4') * Decimal(k_diff - 2)), x_ans,
                  x_ans, x_ans + k_diff, total_stakes,
                  fmt_num(w_m), fmt_num(l_m), fmt_num(area_m)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
