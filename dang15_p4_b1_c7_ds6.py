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

def _fmt_dec_int_p10(num, pow10):
    sign = '-' if num < 0 else ''
    a = abs(num)
    d = 10 ** pow10
    ip = a // d
    fp = a % d
    if fp == 0:
        return '%s%s' % (sign, ip)
    fp_str = str(fp).zfill(pow10).rstrip('0')
    if not fp_str:
        return '%s%s' % (sign, ip)
    return '%s%s,%s' % (sign, ip, fp_str)

def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang15_p4_b1_c7_ds6(self):
    # Dạng 15: Tìm các số thập phân âm dạng -k,ab bị kẹp giữa hai số và thỏa mãn điều kiện a + b = S
    k = random.choice([3, 4, 6, 7])
    S = random.choice([7, 8, 9])
    # Range: -k,65 < -k,ab < -k,25  => k,25 < k,ab < k,65 => ab in [26..64], a + b = S
    lo100 = -(k * 100 + 65)
    hi100 = -(k * 100 + 25)
    s_lo = _fmt_dec_int_p10(lo100, 2)
    s_hi = _fmt_dec_int_p10(hi100, 2)

    valid_pairs = []
    for a in range(10):
        b = S - a
        if 0 <= b <= 9:
            ab = 10 * a + b
            if 25 < ab < 65:
                valid_pairs.append((a, b, '-%s,%s%s' % (k, a, b)))

    valid_str = ';\\;'.join(p[2] for p in valid_pairs)

    noidungcauhoi = ('''Tìm tất cả các số thập phân âm có dạng $x = -%s,ab$ (với $a, b$ là các chữ số từ $0$ đến $9$) thỏa mãn đồng thời hai điều kiện sau:
\\begin{enumEX}[a)]{1}
\\item $%s < x < %s$ và tổng hai chữ số phần thập phân $a + b = %s$.
\\item Sắp xếp các số tìm được theo thứ tự giảm dần và chỉ ra số lớn nhất, số nhỏ nhất.
\\end{enumEX}''' % (k, s_lo, s_hi, S))

    # valid_pairs are sorted ascending in a*10+b -> so neg value is DESCENDING!
    desc_list = [p[2] for p in valid_pairs]
    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đổi dấu bất đẳng thức: $%s < %s,ab < %s$, suy ra $25 < \\overline{ab} < 65$, tức $a \\in \\{2;\\;3;\\;4;\\;5;\\;6\\}$.\\\\
Thử với điều kiện $a + b = %s$ ($0 \\le b \\le 9$) và kiểm tra $25 < \\overline{ab} < 65$, ta tìm được các cặp $(a; b)$ là: %s.\\\\
Vậy các số thập phân âm thỏa mãn là: $%s$.
\\item Sắp xếp các số theo thứ tự giảm dần: $%s$.\\\\
Số lớn nhất là $%s$ và số nhỏ nhất là $%s$.
\\end{enumEX}''' % (
        s_hi[1:], k, s_lo[1:], S,
        ', '.join('(%s; %s)' % (a, b) for a, b, _ in valid_pairs),
        valid_str,
        ' > '.join(desc_list),
        desc_list[0], desc_list[-1]
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
