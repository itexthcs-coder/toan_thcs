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

def bt_dang9_p4_b2_c6_ds6(self):
    # Dạng 9: Tìm số tự nhiên n thỏa mãn kẹp giữa hai phân số bằng quy đồng tử dương và đổi hỗn số
    while True:
        a = random.choice([2, 3, 4])
        c = random.choice([2, 3, 4])
        k = random.choice([12, 18, 24])
        if k % a != 0 or k % c != 0:
            continue
        m1, m2 = k // a, k // c
        b = random.choice([i for i in range(5, 13) if math.gcd(a, i) == 1])
        d_cands = [i for i in range(3, 13) if math.gcd(c, i) == 1]
        if not d_cands:
            continue
        d = random.choice(d_cands)
        R = b * m1
        L = d * m2
        ns = [n for n in range(L + 1, R) if n < k]  # de k/n > 1
        if 3 <= len(ns) <= 6 and all(n < k for n in ns):
            break

    ns_str = '; '.join([str(n) for n in ns])
    mixed_items = []
    for n in ns:
        fr = Fraction(k, n)
        if fr.denominator == 1:
            mixed_items.append('$\\dfrac{%s}{%s} = %s$' % (k, n, fr.numerator))
        else:
            q_n = fr.numerator // fr.denominator
            r_n = fr.numerator % fr.denominator
            mixed_items.append('$\\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}$' % (k, n, fr.numerator, fr.denominator, q_n, r_n, fr.denominator))

    noidungcauhoi = ('''Tìm tất cả các số tự nhiên $n$ khác $0$ thỏa mãn $\\dfrac{%s}{%s} < \\dfrac{%s}{n} < \\dfrac{%s}{%s}$.
\\begin{enumEX}[a)]{1}
\\item Quy đồng tử số các phân số trên để tìm tập hợp các giá trị tự nhiên $n$ thỏa mãn.
\\item Với mỗi giá trị $n$ tìm được, hãy rút gọn phân số $\\dfrac{%s}{n}$ và viết dưới dạng hỗn số dương (hoặc số tự nhiên nếu chia hết).
\\end{enumEX}''' % (a, b, k, c, d, k))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Quy đồng các phân số về cùng tử số dương $\\text{BCNN}(%s, %s, %s) = %s$:\\\\
$\\dfrac{%s}{%s} = \\dfrac{%s \\cdot %s}{%s \\cdot %s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} = \\dfrac{%s \\cdot %s}{%s \\cdot %s} = \\dfrac{%s}{%s}$.\\\\
Khi đó điều kiện trở thành: $\\dfrac{%s}{%s} < \\dfrac{%s}{n} < \\dfrac{%s}{%s}$.\\\\
Trong hai phân số dương cùng tử số, phân số nào có mẫu lớn hơn thì nhỏ hơn, nên suy ra $%s < n < %s$.\\\\
Vì $n \\in \\mathbb{N}^*$ nên $n \\in \\{%s\\}$.
\\item Lần lượt thay từng giá trị của $n$ vào $\\dfrac{%s}{n}$ ta được:\\\\
%s.
\\end{enumEX}''' % (
        a, k, c, k,
        a, b, a, m1, b, m1, k, R,
        c, d, c, m2, d, m2, k, L,
        k, R, k, k, L,
        L, R, ns_str,
        k, ';\\\\\n'.join(mixed_items)
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
