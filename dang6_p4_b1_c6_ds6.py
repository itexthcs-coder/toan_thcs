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

def bt_dang6_p4_b1_c6_ds6(self):
    # Dạng 6: Liệt kê các phân số bằng phân số cho trước thỏa mãn điều kiện tử, mẫu và lập bảng
    pairs = [(-2, 3), (-3, 4), (-2, 5), (3, 4), (2, 5)]
    p, q = random.choice(pairs)
    k_ref = random.choice([-2, 2, 3])
    a_ref, b_ref = p * k_ref, q * k_ref
    M = random.choice([16, 18, 20, 22])
    while M <= q:
        M = 20

    # Liet ke cac phan so co mau nguyen duong < M
    pos_list = [(p * i, q * i) for i in range(1, (M - 1) // q + 1)]
    pos_str = ', '.join(['\\dfrac{%s}{%s}' % (x[0], x[1]) for x in pos_list])

    noidungcauhoi = (
        'Cho phân số $A = \\dfrac{%s}{%s}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm phân số tối giản có mẫu số dương bằng phân số $A$.\n'
        '\\item Viết tất cả các phân số bằng phân số $A$ sao cho mẫu số là số nguyên dương nhỏ hơn $%s$, rồi tính tổng các tử số và tổng các mẫu số của các phân số đó.\n'
        '\\end{enumEX}'
        % (a_ref, b_ref, M)
    )

    sum_tu = sum(x[0] for x in pos_list)
    sum_mau = sum(x[1] for x in pos_list)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chia cả tử số và mẫu số của $A = \\dfrac{%s}{%s}$ cho $%s$, ta được phân số tối giản có mẫu dương là $\\dfrac{%s}{%s}$.\n'
        '\\item Mọi phân số bằng $\\dfrac{%s}{%s}$ đều có dạng $\\dfrac{%sk}{%sk}$ với $k \\in \\mathbb{Z}, k \\neq 0$.\\\\\n'
        'Vì mẫu số là số nguyên dương nhỏ hơn $%s$ nên $0 < %sk < %s$ với $k \\in \\mathbb{N}^*$, suy ra $1 \\le k \\le %s$.\\\\\n'
        'Lần lượt thay $k = 1, 2, \\dots, %s$, ta được $%s$ phân số thỏa mãn là: $%s$.\\\\\n'
        'Tổng các tử số là: $%s = %s$.\\\\\n'
        'Tổng các mẫu số là: $%s = %s$.\n'
        '\\end{enumEX}'
        % (a_ref, b_ref, k_ref, p, q, p, q, p, q, M, q, M, len(pos_list), len(pos_list), len(pos_list), pos_str, ' + '.join(['(%s)' % x[0] if x[0] < 0 else str(x[0]) for x in pos_list]), sum_tu, ' + '.join(str(x[1]) for x in pos_list), sum_mau)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
