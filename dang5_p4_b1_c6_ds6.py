# -*- coding: utf-8 -*-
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
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang5_p4_b1_c6_ds6(self):
    # Dạng 5: Giải bài toán tìm x nguyên dạng (x - m)/b = c/(x - m)
    triples = [(2, 8, 4), (3, 12, 6), (4, 9, 6), (2, 18, 6), (3, 27, 9), (4, 16, 8), (5, 20, 10)]
    b, c, k = random.choice(triples)
    if random.choice([True, False]):
        b_s, c_s = b, c
    else:
        b_s, c_s = -b, -c
    m = random.choice([-6, -4, -3, 2, 3, 5, 7])
    x1 = m + k
    x2 = m - k

    if m > 0:
        expr = 'x - %s' % m
        cond = 'x \\neq %s' % m
        step1 = 'x - %s = %s \\Rightarrow x = %s' % (m, k, x1)
        step2 = 'x - %s = -%s \\Rightarrow x = %s' % (m, k, x2)
    else:
        expr = 'x + %s' % (-m)
        cond = 'x \\neq %s' % m
        step1 = 'x + %s = %s \\Rightarrow x = %s' % (-m, k, x1)
        step2 = 'x + %s = -%s \\Rightarrow x = %s' % (-m, k, x2)

    noidungcauhoi = (
        'Tìm tất cả các số nguyên $x$ thỏa mãn đẳng thức:\\\\\n'
        '$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Nêu điều kiện của $x$ để $\\dfrac{%s}{%s}$ là một phân số và tìm tất cả các số nguyên $x$ thỏa mãn đẳng thức trên.\n'
        '\\item Kiểm tra lại từng giá trị tìm được và tính tổng bình phương các nghiệm (hoặc tổng giá trị tuyệt đối các nghiệm).\n'
        '\\end{enumEX}'
        % (expr, b_s, c_s, expr, c_s, expr)
    )

    f_x1 = Fraction(x1 - m, b_s)
    f_x2 = Fraction(x2 - m, b_s)
    sum_abs = abs(x1) + abs(x2)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Điều kiện để $\\dfrac{%s}{%s}$ là phân số là mẫu số khác $0$, tức $%s \\neq 0 \\Rightarrow %s$.\\\\\n'
        'Áp dụng quy tắc bằng nhau của hai phân số, ta có:\\\\\n'
        '$(%s) \\cdot (%s) = (%s) \\cdot (%s) \\Rightarrow (%s)^2 = %s$.\\\\\n'
        'Vì $%s = %s^2 = (-%s)^2$ nên xảy ra hai trường hợp:\\\\\n'
        '- Trường hợp 1: $%s$ (thỏa mãn điều kiện $%s$).\\\\\n'
        '- Trường hợp 2: $%s$ (thỏa mãn điều kiện $%s$).\\\\\n'
        'Vậy $x \\in \\{%s; %s\\}$.\n'
        '\\item Thử lại:\\\\\n'
        '- Với $x = %s$: hai vế đều bằng $\\dfrac{%s}{%s}$.\\\\\n'
        '- Với $x = %s$: hai vế đều bằng $\\dfrac{%s}{%s}$.\\\\\n'
        'Tổng các giá trị tuyệt đối của các nghiệm tìm được là: $|%s| + |%s| = %s + %s = %s$.\n'
        '\\end{enumEX}'
        % (c_s, expr, expr, cond, expr, expr, b_s, c_s, expr, k * k, k * k, k, k, step1, cond, step2, cond, x2, x1, x1, f_x1.numerator, f_x1.denominator, x2, f_x2.numerator, f_x2.denominator, x1, x2, abs(x1), abs(x2), sum_abs)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
