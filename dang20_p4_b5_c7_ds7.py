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

def bt_dang20_p4_b5_c7_ds7(self):
    # Dạng 20: Ứng dụng Kinh doanh - Chia đa thức doanh thu tìm đơn giá bán và tính lợi nhuận (tabular)
    n1 = random.choice([2, 3])
    n0 = random.choice([4, 5])
    p2 = random.choice([1, 2])
    p1 = random.choice([3, 4])
    p0 = random.choice([6, 8])
    c1 = random.choice([1, 2])
    c0 = random.choice([2, 3])

    n_dict = {1: n1, 0: n0}
    p_dict = {2: p2, 1: p1, 0: p0}
    r_dict = mul_poly_dicts(n_dict, p_dict)
    cost_per = {1: c1, 0: c0}
    total_cost = mul_poly_dicts(n_dict, cost_per)
    profit_dict = add_poly_dicts(r_dict, total_cost, sign=-1)
    x0 = random.choice([2, 3])
    prof_x0 = eval_poly(profit_dict, x0)

    tab_tex = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|}\n'
        '\\hline\n'
        '\\textbf{Chỉ tiêu tài chính} & \\textbf{Biểu thức theo $x$} \\\\ \n'
        '\\hline\n'
        'Tổng doanh thu (triệu đồng) & $%s$ \\\\ \n'
        '\\hline\n'
        'Số lượng sản phẩm tiêu thụ & $%s$ \\\\ \n'
        '\\hline\n'
        'Chi phí sản xuất $1$ sản phẩm (triệu đồng) & $%s$ \\\\ \n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % (fmt_poly(r_dict), fmt_poly(n_dict), fmt_poly(cost_per))

    noidungcauhoi = ('Một xưởng sản xuất thống kê tình hình kinh doanh theo biến $x \\in \\mathbb{N}^*$ như bảng sau:\n%s\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Dùng phép chia đa thức để tìm đa thức $P(x)$ biểu thị giá bán $1$ sản phẩm.\n'
                     '\\item Lập đa thức $L(x)$ biểu thị tổng lợi nhuận của xưởng (doanh thu trừ tổng chi phí) và tính $L(%s)$.\n'
                     '\\end{enumEX}' % (tab_tex, x0))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Giá bán $1$ sản phẩm là thương của tổng doanh thu và số sản phẩm:\\\\\n'
               '$P(x) = (%s) : (%s) = %s$ (triệu đồng).\n'
               '\\item Tổng chi phí sản xuất là $(%s)(%s) = %s$ (triệu đồng).\\\\\n'
               'Đa thức biểu thị tổng lợi nhuận là $L(x) = (%s) - (%s) = %s$ (triệu đồng).\\\\\n'
               'Khi $x = %s$, lợi nhuận của xưởng là $L(%s) = %s$ triệu đồng.\n'
               '\\end{enumEX}'
               % (fmt_poly(r_dict), fmt_poly(n_dict), fmt_poly(p_dict),
                  fmt_poly(n_dict), fmt_poly(cost_per), fmt_poly(total_cost),
                  fmt_poly(r_dict), fmt_poly(total_cost), fmt_poly(profit_dict),
                  x0, x0, prof_x0))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
