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

def _fmt_dec(val):
    if isinstance(val, Fraction):
        d = Decimal(val.numerator) / Decimal(val.denominator)
    elif isinstance(val, Decimal):
        d = val
    else:
        d = Decimal(str(val))
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    if s == '-0':
        s = '0'
    return s.replace('.', ',')

def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang12_p4_b2_c7_ds6(self):
    # Dạng 12: Hoàn thiện sơ đồ chuỗi phép tính ba bước xuôi và kiểm tra phép toán ngược (TikZ cố định tọa độ)
    x0 = -Fraction(random.choice([12, 16, 24]), 10)
    k1 = -Fraction(random.choice([15, 25]), 10)
    add_v = -Fraction(random.choice([14, 26]), 10)
    div_v = -Fraction(random.choice([4, 5]), 10)

    A = x0 * k1
    B = A + add_v
    C = B / div_v

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (1.6,0.9) node[pos=.5] {$%s$};\n'
        '\\draw[line width=1pt, ->] (1.6,0.45) -- (3.3,0.45) node[midway, above=2pt] {$\\cdot (%s)$};\n'
        '\\draw[line width=1pt] (3.3,0) rectangle (4.7,0.9) node[pos=.5] {$A$};\n'
        '\\draw[line width=1pt, ->] (4.7,0.45) -- (6.5,0.45) node[midway, above=2pt] {$+ (%s)$};\n'
        '\\draw[line width=1pt] (6.5,0) rectangle (7.9,0.9) node[pos=.5] {$B$};\n'
        '\\draw[line width=1pt, ->] (7.9,0.45) -- (9.7,0.45) node[midway, above=2pt] {$: (%s)$};\n'
        '\\draw[line width=1pt] (9.7,0) rectangle (11.1,0.9) node[pos=.5] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (_fmt_dec(x0), _fmt_dec(k1), _fmt_dec(add_v), _fmt_dec(div_v))

    noidungcauhoi = ('''Cho sơ đồ chuỗi phép tính dưới đây:\n%s
\\begin{enumEX}[a)]{1}
\\item Tính các số thích hợp điền vào các ô $A, B, C$.
\\item Từ giá trị $C$ vừa tìm được, hãy thực hiện chuỗi phép toán ngược lại để kiểm chứng kết quả quay về đúng số ban đầu $%s$.
\\end{enumEX}''' % (tikz, _fmt_dec(x0)))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Tính lần lượt theo chiều mũi tên:\\\\
$A = (%s) \\cdot (%s) = %s$;\\\\
$B = %s + (%s) = %s$;\\\\
$C = %s : (%s) = %s$.
\\item Thực hiện các phép toán ngược từ $C$:\\\\
$B = (%s) \\cdot (%s) = %s$;\\\\
$A = %s - (%s) = %s$;\\\\
Số ban đầu là $%s : (%s) = %s$ (khớp với đề bài).
\\end{enumEX}''' % (
        _fmt_dec(x0), _fmt_dec(k1), _fmt_dec(A),
        _fmt_dec(A), _fmt_dec(add_v), _fmt_dec(B),
        _fmt_dec(B), _fmt_dec(div_v), _fmt_dec(C),
        _fmt_dec(C), _fmt_dec(div_v), _fmt_dec(B),
        _fmt_dec(B), _fmt_dec(add_v), _fmt_dec(A),
        _fmt_dec(A), _fmt_dec(k1), _fmt_dec(x0)
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
