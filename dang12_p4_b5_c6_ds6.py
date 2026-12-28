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

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

def _fmt_mixed(f):
    f = Fraction(f)
    q = f.numerator // f.denominator
    r = f.numerator % f.denominator
    if r == 0:
        return str(q)
    return '%s\\dfrac{%s}{%s}' % (q, r, f.denominator)

def bt_dang12_p4_b5_c6_ds6(self):
    # Dạng 12: Chứng minh tính chất phân số m/n (0 < m < n) với số dương A và áp dụng số cụ thể
    n = random.choice([4, 5, 6, 7])
    m = random.choice([i for i in range(2, n) if math.gcd(i, n) == 1])
    A0 = m * n * random.choice([2, 3, 4])
    f_mn = Fraction(m, n)
    P_val = int(A0 * f_mn)
    Q_val = int(Fraction(A0) / f_mn)

    noidungcauhoi = ('''Cho số dương $A$ và phân số $\\dfrac{m}{n}$ với $0 < m < n$ ($m, n \\in \\mathbb{N}^*$).
\\begin{enumEX}[a)]{1}
\\item Chứng minh rằng giá trị $\\dfrac{m}{n}$ của $A$ luôn nhỏ hơn $A$, còn số $B$ biết $\\dfrac{m}{n}$ của $B$ bằng $A$ luôn lớn hơn $A$.
\\item Áp dụng với $A = %s$ và $\\dfrac{m}{n} = \\dfrac{%s}{%s}$, hãy tính giá trị $P$ bằng $\\dfrac{%s}{%s}$ của $A$, tính số $B$ biết $\\dfrac{%s}{%s}$ của $B$ bằng $A$, rồi tính hiệu $B - P$.
\\end{enumEX}''' % (A0, m, n, m, n, m, n))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Vì $0 < m < n$ và $n > 0$ nên $0 < \\dfrac{m}{n} < 1$ và $\\dfrac{n}{m} > 1$.\\\\
Do $A > 0$, nhân hai vế của $\\dfrac{m}{n} < 1$ với $A$ ta được $A \\cdot \\dfrac{m}{n} < A$ (vì $\\dfrac{A \\cdot m}{n} < \\dfrac{A \\cdot n}{n} = A$).\\\\
Mặt khác, $B = A : \\dfrac{m}{n} = A \\cdot \\dfrac{n}{m} > A \\cdot 1 = A$. Vậy $P < A < B$.
\\item Áp dụng với $A = %s$ và $\\dfrac{m}{n} = \\dfrac{%s}{%s}$:\\\\
$P = %s \\cdot \\dfrac{%s}{%s} = %s$;\\\\
$B = %s : \\dfrac{%s}{%s} = %s$.\\\\
Hiệu $B - P = %s - %s = %s$ (và đúng thỏa mãn $%s < %s < %s$).
\\end{enumEX}''' % (
        A0, m, n,
        A0, m, n, P_val,
        A0, m, n, Q_val,
        Q_val, P_val, Q_val - P_val, P_val, A0, Q_val
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
