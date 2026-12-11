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

def bt_dang18_p4_b5_c7_ds7(self):
    # Dạng 18: Ứng dụng Thực tế - Lập đa thức cước taxi và bài toán ngược tìm số km (Bài 7.42 + tabular)
    configs = [
        (8000, 11000, Decimal('0.5'), 9, 12),
        (10000, 12000, Decimal('0.5'), 8, 15),
        (9000, 14000, Decimal('0.5'), 10, 11),
    ]
    p0, r, d0, x_km1, x_km2 = random.choice(configs)
    p0_k = p0 // 1000
    r_k = r // 1000
    c0_k = Decimal(p0_k) - d0 * Decimal(r_k)
    t_dict = {1: Decimal(r_k), 0: c0_k}
    val1 = Decimal(r_k) * Decimal(x_km1) + c0_k
    val2 = Decimal(r_k) * Decimal(x_km2) + c0_k

    tab_tex = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|}\n'
        '\\hline\n'
        '\\textbf{Chặng hành trình} & \\textbf{Giá cước (nghìn đồng)} \\\\ \n'
        '\\hline\n'
        '$%s\\text{ km}$ đầu tiên & $%s$ \\\\ \n'
        '\\hline\n'
        'Mỗi $\\text{km}$ tiếp theo & $%s$ \\\\ \n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % (fmt_num(d0), p0_k, r_k)

    noidungcauhoi = ('Một hãng taxi quy định giá cước theo bảng dưới đây:\n%s\nGiả sử một người thuê xe đi $x\\text{ km}$ ($x > %s$).\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Chứng tỏ biểu thức biểu thị số tiền phải trả là một đa thức $T(x)$ (đơn vị: nghìn đồng). Tìm bậc, hệ số cao nhất và hệ số tự do của $T(x)$.\n'
                     '\\item Giá trị của đa thức tại $x = %s$ nói lên điều gì?\n'
                     '\\item Một hành khách trả tổng cộng $%s$ nghìn đồng. Hỏi người đó đã đi bao nhiêu kilômét?\n'
                     '\\end{enumEX}' % (tab_tex, fmt_num(d0), x_km1, fmt_num(val2)))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Tổng số tiền phải trả là: $T(x) = %s + %s(x - %s) = %s$ (nghìn đồng).\\\\\n'
               'Đây là một đa thức bậc $1$, có hệ số cao nhất là $%s$ và hệ số tự do là $%s$.\n'
               '\\item Khi $x = %s$, ta có $T(%s) = %s$. Giá trị này cho biết đi quãng đường $%s\\text{ km}$ phải trả $%s$ nghìn đồng.\n'
               '\\item Từ $%s = %s \\Leftrightarrow %sx = %s \\Leftrightarrow x = %s\\text{ (km)}$.\n'
               '\\end{enumEX}'
               % (p0_k, r_k, fmt_num(d0), fmt_poly(t_dict), r_k, fmt_num(c0_k),
                  x_km1, x_km1, fmt_num(val1), x_km1, fmt_num(val1),
                  fmt_poly(t_dict), fmt_num(val2), r_k, fmt_num(val2 - c0_k), x_km2))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
