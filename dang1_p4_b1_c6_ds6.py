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

def bt_dang1_p4_b1_c6_ds6(self):
    # Dạng 1: Phân loại cách viết phân số, viết phép chia sang phân số và đưa về mẫu dương
    a1 = random.choice([-9, -7, -5, 5, 7, 11])
    b1 = random.choice([-8, -4, -3])
    while math.gcd(abs(a1), abs(b1)) != 1:
        b1 = -11
    dec_v = random.choice(['1,5', '2,4', '-3,5', '0,6'])
    z_num = random.choice([-5, 3, 7])
    b_zero_tu = random.choice([-9, -7, 5, 8])
    n_int = random.choice([-6, -4, 8])
    a_div1 = random.choice([-11, -7, -5, 5, 7])
    b_div1 = random.choice([-9, -6, -4])

    noidungcauhoi = (
        'Cho các cách viết sau: $\\dfrac{%s}{%s}$; $\\dfrac{%s}{5}$; $\\dfrac{%s}{0}$; $\\dfrac{0}{%s}$; $%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Cách viết nào cho ta một phân số? Với mỗi phân số tìm được, hãy xác định tử số, mẫu số và viết lại các phân số đó dưới dạng có mẫu số dương.\n'
        '\\item Viết kết quả các phép chia $(%s) : (%s)$ và $0 : (%s)$ dưới dạng phân số có mẫu số dương.\n'
        '\\end{enumEX}'
        % (a1, b1, dec_v, z_num, b_zero_tu, n_int, a_div1, b_div1, b1)
    )

    extra_bzero = ' (nếu viết mẫu dương: $\\dfrac{0}{%s}$)' % (-b_zero_tu) if b_zero_tu < 0 else ''
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Theo định nghĩa, $\\dfrac{a}{b}$ là phân số khi $a, b \\in \\mathbb{Z}$ và $b \\neq 0$:\\\\\n'
        '- Cách viết $\\dfrac{%s}{5}$ không phải phân số vì tử số $%s \\notin \\mathbb{Z}$.\\\\\n'
        '- Cách viết $\\dfrac{%s}{0}$ không phải phân số vì mẫu số bằng $0$.\\\\\n'
        '- Cách viết $%s$ là số nguyên (có thể biểu diễn dưới dạng phân số $\\dfrac{%s}{1}$ có tử số $%s$, mẫu số $1$).\\\\\n'
        '- Các cách viết $\\dfrac{%s}{%s}$ (tử số $%s$, mẫu số $%s$) và $\\dfrac{0}{%s}$ (tử số $0$, mẫu số $%s$) đều là phân số.\\\\\n'
        'Đưa về mẫu số dương: $\\dfrac{%s}{%s} = \\dfrac{(%s)\\cdot(-1)}{(%s)\\cdot(-1)} = \\dfrac{%s}{%s}$%s.\n'
        '\\item Ta có: $(%s) : (%s) = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$; và $0 : (%s) = \\dfrac{0}{%s} = \\dfrac{0}{%s}$.\n'
        '\\end{enumEX}'
        % (dec_v, dec_v, z_num, n_int, n_int, n_int, a1, b1, a1, b1, b_zero_tu, b_zero_tu, a1, b1, a1, b1, -a1, -b1, extra_bzero, a_div1, b_div1, a_div1, b_div1, -a_div1, -b_div1, b1, b1, -b1)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
