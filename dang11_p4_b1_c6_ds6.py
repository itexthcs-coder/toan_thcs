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

def bt_dang11_p4_b1_c6_ds6(self):
    # Dạng 11: Chứng minh phân số chứa tham số n (2n+1)/(3n+2) hoặc (an+b)/(cn+d) luôn tối giản
    # Chon he so (a, b, c, d) sao cho |a*d - b*c| = 1:
    configs = [
        (2, 1, 3, 2, 3, 2, 1),   # 3*(2n+1) - 2*(3n+2) = -1 -> 2*(3n+2) - 3*(2n+1) = 1
        (3, 2, 4, 3, 4, 3, 1),   # 4*(3n+2) - 3*(4n+3) = -1 -> 3*(4n+3) - 4*(3n+2) = 1
        (2, 3, 3, 4, 3, 2, 1),   # 3*(2n+3) - 2*(3n+4) = 1
        (3, 4, 4, 5, 4, 3, 1),   # 4*(3n+4) - 3*(4n+5) = 1
        (4, 1, 5, 1, 5, 4, 1)    # 5*(4n+1) - 4*(5n+1) = 1
    ]
    a, b, c, d, m1, m2, _ = random.choice(configs)
    # Tinh he so sao cho u*(an+b) - v*(cn+d) = 1 hoac v*(cn+d) - u*(an+b) = 1:
    diff = c * b - a * d
    if diff == 1:
        expr_proof = '%s(%sn + %s) - %s(%sn + %s) = 1' % (c, a, b, a, c, d)
        text_mul = 'lấy $%s$ nhân với tử số trừ đi $%s$ nhân với mẫu số' % (c, a)
    else:
        expr_proof = '%s(%sn + %s) - %s(%sn + %s) = 1' % (a, c, d, c, a, b)
        text_mul = 'lấy $%s$ nhân với mẫu số trừ đi $%s$ nhân với tử số' % (a, c)

    n_test = random.choice([1, 2, 3, 4, 5])
    tu_t = a * n_test + b
    mau_t = c * n_test + d

    noidungcauhoi = (
        'Cho phân số $P = \\dfrac{%sn + %s}{%sn + %s}$ với $n$ là số tự nhiên.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh rằng $P$ luôn là phân số tối giản với mọi số tự nhiên $n$.\n'
        '\\item Thay $n = %s$ vào $P$ để kiểm tra kết quả câu a) và viết phân số đối (hoặc phân số có mẫu âm bằng $P$).\n'
        '\\end{enumEX}'
        % (a, b, c, d, n_test)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $n \\in \\mathbb{N}$ nên mẫu số $%sn + %s \\neq 0$, do đó $P$ là phân số.\\\\\n'
        'Gọi $d$ là ước chung của tử số $%sn + %s$ và mẫu số $%sn + %s$ ($d \\in \\mathbb{Z}, d \\neq 0$).\\\\\n'
        'Khi đó $%sn + %s$ chia hết cho $d$ và $%sn + %s$ chia hết cho $d$.\\\\\n'
        'Theo tính chất chia hết của một hiệu, khi %s thì hiệu thu được cũng chia hết cho $d$:\\\\\n'
        '$%s$.\\\\\n'
        'Suy ra $1$ chia hết cho $d$, do đó $d \\in \\{1; -1\\}$.\\\\\n'
        'Vậy tử số và mẫu số chỉ có ước chung là $1$ và $-1$, chứng tỏ $P$ luôn là phân số tối giản với mọi $n \\in \\mathbb{N}$.\n'
        '\\item Thay $n = %s$ vào $P$, ta được: $P = \\dfrac{%s \\cdot %s + %s}{%s \\cdot %s + %s} = \\dfrac{%s}{%s}$.\\\\\n'
        'Vì $\\text{ƯCLN}(%s, %s) = 1$ nên $\\dfrac{%s}{%s}$ đúng là phân số tối giản.\\\\\n'
        'Viết $P$ dưới dạng phân số bằng nó có mẫu âm bằng cách nhân cả tử và mẫu với $-1$: $\\dfrac{%s}{%s} = \\dfrac{-%s}{-%s}$.\n'
        '\\end{enumEX}'
        % (c, d, a, b, c, d, a, b, c, d, text_mul, expr_proof, n_test, a, n_test, b, c, n_test, d, tu_t, mau_t, tu_t, mau_t, tu_t, mau_t, tu_t, mau_t, tu_t, mau_t)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
