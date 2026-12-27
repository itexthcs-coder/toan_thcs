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

def bt_dang4_p4_b1_c6_ds6(self):
    # Dạng 4: Tìm các số nguyên x, y, z từ dãy phân số bằng nhau và tính tổng
    p = random.choice([-4, -3, -2, 2, 3, 4])
    q = random.choice([3, 5, 7])
    while math.gcd(abs(p), q) != 1:
        q = 5
    k0 = random.choice([2, 3])
    k1 = random.choice([-4, -3])
    k2 = random.choice([4, 5])
    k3 = random.choice([6, 7])
    m = random.choice([-5, -3, 2, 4])

    a, b = p * k0, q * k0
    x_ans, d1 = p * k1, q * k1
    c2, y_ans = p * k2, q * k2
    z_target, d3 = p * k3, q * k3
    z_ans = z_target + m
    sum_xyz = x_ans + y_ans + z_ans

    if m > 0:
        z_expr = 'z - %s' % m
        step_z = 'z = %s + %s = %s' % (z_target, m, z_ans)
    else:
        z_expr = 'z + %s' % (-m)
        step_z = 'z = %s - %s = %s' % (z_target, -m, z_ans)

    noidungcauhoi = (
        'Tìm các số nguyên $x, y, z$ thỏa mãn dãy phân số bằng nhau:\\\\\n'
        '$\\dfrac{%s}{%s} = \\dfrac{x}{%s} = \\dfrac{%s}{y} = \\dfrac{%s}{%s}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm lần lượt giá trị các số nguyên $x, y, z$.\n'
        '\\item Tính giá trị của tổng $S = x + y + z$.\n'
        '\\end{enumEX}'
        % (a, b, d1, c2, z_expr, d3)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Rút gọn phân số đầu tiên: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\\n'
        '- Từ $\\dfrac{x}{%s} = \\dfrac{%s}{%s} \\Rightarrow %s \\cdot x = (%s) \\cdot (%s) = %s \\Rightarrow x = %s$.\\\\\n'
        '- Từ $\\dfrac{%s}{y} = \\dfrac{%s}{%s} \\Rightarrow (%s) \\cdot y = %s \\cdot %s = %s \\Rightarrow y = %s$.\\\\\n'
        '- Từ $\\dfrac{%s}{%s} = \\dfrac{%s}{%s} \\Rightarrow %s \\cdot (%s) = (%s) \\cdot %s = %s \\Rightarrow %s = %s \\Rightarrow %s$.\n'
        '\\item Thay $x = %s, y = %s, z = %s$ vào biểu thức $S$, ta được:\\\\\n'
        '$S = (%s) + (%s) + (%s) = %s$.\n'
        '\\end{enumEX}'
        % (a, b, p, q, d1, p, q, q, p, d1, p * d1, x_ans, c2, p, q, p, c2, q, c2 * q, y_ans, z_expr, d3, p, q, q, z_expr, p, d3, p * d3, z_expr, z_target, step_z, x_ans, y_ans, z_ans, x_ans, y_ans, z_ans, sum_xyz)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
