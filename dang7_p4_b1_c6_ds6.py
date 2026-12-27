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

def bt_dang7_p4_b1_c6_ds6(self):
    # Dạng 7: Tìm phân số bằng phân số cho trước khi biết tổng (hoặc hiệu) và tích của tử và mẫu
    pairs = [(2, 5), (3, 5), (3, 7), (4, 7), (2, 7), (3, 4)]
    p, q = random.choice(pairs)
    k_ref = random.choice([2, 3, -2])
    c_ref, d_ref = p * k_ref, q * k_ref

    k1 = random.choice([3, 4, 5, 6])
    a1, b1 = p * k1, q * k1
    tong = a1 + b1

    k2 = random.choice([2, 3, 4])
    a2, b2 = p * k2, q * k2
    tich = a2 * b2

    noidungcauhoi = (
        'Tìm hai số nguyên dương $a, b$ lập thành phân số $\\dfrac{a}{b}$ bằng phân số $\\dfrac{%s}{%s}$ trong mỗi trường hợp sau:\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tổng $a + b = %s$.\n'
        '\\item Tích $a \\cdot b = %s$.\n'
        '\\end{enumEX}'
        % (c_ref, d_ref, tong, tich)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Rút gọn $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (phân số tối giản).\\\\\n'
        'Vì $\\dfrac{a}{b} = \\dfrac{%s}{%s}$ và $a, b \\in \\mathbb{N}^*$ nên $a = %sk$, $b = %sk$ ($k \\in \\mathbb{N}^*$).\\\\\n'
        'Theo đề bài: $a + b = %s \\Rightarrow %sk + %sk = %s \\Rightarrow %sk = %s \\Rightarrow k = %s$.\\\\\n'
        'Vậy $a = %s \\cdot %s = %s$ và $b = %s \\cdot %s = %s$, phân số cần tìm là $\\dfrac{%s}{%s}$.\n'
        '\\item Tương tự, đặt $a = %sk$, $b = %sk$ ($k \\in \\mathbb{N}^*$).\\\\\n'
        'Theo đề bài: $a \\cdot b = %s \\Rightarrow (%sk) \\cdot (%sk) = %s \\Rightarrow %s k^2 = %s \\Rightarrow k^2 = %s \\Rightarrow k = %s$.\\\\\n'
        'Vậy $a = %s \\cdot %s = %s$ và $b = %s \\cdot %s = %s$, phân số cần tìm là $\\dfrac{%s}{%s}$.\n'
        '\\end{enumEX}'
        % (c_ref, d_ref, p, q, p, q, p, q, tong, p, q, tong, p + q, tong, k1, p, k1, a1, q, k1, b1, a1, b1, p, q, tich, p, q, tich, p * q, tich, k2 * k2, k2, p, k2, a2, q, k2, b2, a2, b2)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
