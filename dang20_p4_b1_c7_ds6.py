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

def bt_dang20_p4_b1_c7_ds6(self):
    # Dạng 20 (Thực tế): Theo dõi mực nước sông qua 5 ngày trên thước đo chuẩn 0 m (TikZ cố định tọa độ)
    v1 = random.choice([45, 65, 85])          # +0,45..+0,85 m
    v2 = 0
    v3 = -random.choice([115, 125, 135])      # -1,15..-1,35 m
    n4 = -random.choice([16, 17, 18, 19])     # /10 -> -1,6..-1,9 m (dưới mức -1,5 m!)
    v4 = n4 * 10
    v5 = -random.choice([205, 225, 245])      # -2,05..-2,45 m (thấp nhất)

    s1, s3, s4, s5 = (
        _fmt_dec_int_p10(v1, 2), _fmt_dec_int_p10(v3, 2),
        _fmt_dec_int_p10(v4, 2), _fmt_dec_int_p10(v5, 2)
    )

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (0,0) -- (0,4.0);\n'
        '\\draw[line width=1pt, dashed] (0,2.5) -- (4.6,2.5);\n'
        '\\draw[line width=1pt] (-0.15,2.5) -- (0.15,2.5);\n'
        '\\node[left=4pt] at (-0.15,2.5) {$0\\text{ m}$};\n'
        '\\fill (1.6,3.3) circle (1.5pt) node[right=4pt] {Ngày 1: $+%s\\text{ m}$};\n'
        '\\fill (1.6,2.5) circle (1.5pt) node[above right=2pt] {Ngày 2: $0\\text{ m}$};\n'
        '\\fill (1.6,1.8) circle (1.5pt) node[right=4pt] {Ngày 3: $%s\\text{ m}$};\n'
        '\\fill (1.6,1.1) circle (1.5pt) node[right=4pt] {Ngày 4: $\\dfrac{%s}{10}\\text{ m}$};\n'
        '\\fill (1.6,0.4) circle (1.5pt) node[right=4pt] {Ngày 5: $%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (s1, s3, n4, s5)

    noidungcauhoi = ('''Quan sát thước đo mực nước sông so với mức chuẩn $0\\text{ m}$ trong 5 ngày liên tiếp dưới đây:\n%s
\\begin{enumEX}[a)]{1}
\\item Viết tất cả các số đo mực nước dưới dạng số thập phân và phân số thập phân.
\\item Sắp xếp các ngày theo thứ tự mực nước tăng dần (từ thấp đến cao) và chỉ ra những ngày nào mực nước xuống dưới mức cảnh báo hạn $-1,5\\text{ m}$.
\\end{enumEX}''' % tikz)

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đổi mực nước ngày 4: $\\dfrac{%s}{10} = %s\\text{ m}$.\\\\
Dạng số thập phân của 5 ngày là: $%s$; $0$; $%s$; $%s$; $%s$.\\\\
Dạng phân số thập phân tương ứng: $\\dfrac{%s}{100}$; $\\dfrac{0}{10}$; $\\dfrac{%s}{100}$; $\\dfrac{%s}{10}$; $\\dfrac{%s}{100}$.
\\item So sánh các số đo: $%s < %s < %s < 0 < %s$.\\\\
Thứ tự các ngày theo mực nước từ thấp đến cao là: Ngày 5, Ngày 4, Ngày 3, Ngày 2, Ngày 1.\\\\
Vì $%s < -1,5$ và $%s < -1,5 < %s$ nên những ngày mực nước xuống dưới mức cảnh báo $-1,5\\text{ m}$ là Ngày 4 và Ngày 5.
\\end{enumEX}''' % (
        n4, s4, s1, s3, s4, s5,
        v1, v3, n4, v5,
        s5, s4, s3, s1,
        s5, s4, s3
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
