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

def bt_dang17_p4_b1_c7_ds6(self):
    # Dạng 17 (Thực tế): Nhiệt độ đông đặc của các chất và dự đoán trạng thái ở hai mức nhiệt độ âm
    t_alc = -random.choice([1145, 1172])
    t_ace = -random.choice([946, 954])
    t_hg = -3883
    s_alc, s_ace, s_hg = _fmt_dec_int_p10(t_alc, 1), _fmt_dec_int_p10(t_ace, 1), _fmt_dec_int_p10(t_hg, 2)

    noidungcauhoi = ('''Nhiệt độ đông đặc của rượu, axeton, thủy ngân và nước lần lượt là: $\\left(\\dfrac{%s}{10}\\right)^\\circ\\text{C}$; $%s^\\circ\\text{C}$; $%s^\\circ\\text{C}$ và $0^\\circ\\text{C}$.
\\begin{enumEX}[a)]{1}
\\item Viết nhiệt độ đông đặc của cả bốn chất dưới dạng số thập phân và phân số thập phân.
\\item Sắp xếp nhiệt độ đông đặc của bốn chất theo thứ tự từ thấp đến cao.
\\item Xác định trạng thái (rắn hay lỏng) của rượu, axeton và thủy ngân khi đặt trong buồng làm lạnh ở nhiệt độ $-45^\\circ\\text{C}$ và ở nhiệt độ $-100^\\circ\\text{C}$.
\\end{enumEX}''' % (t_alc, s_ace, s_hg))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Dạng số thập phân: rượu ($%s^\\circ\\text{C}$), axeton ($%s^\\circ\\text{C}$), thủy ngân ($%s^\\circ\\text{C}$), nước ($0^\\circ\\text{C}$).\\\\
Dạng phân số thập phân: $\\dfrac{%s}{10}$; $\\dfrac{%s}{10}$; $\\dfrac{-3\\,883}{100}$; $\\dfrac{0}{10}$.
\\item Sắp xếp từ thấp đến cao: $%s < %s < %s < 0$ (tức là: rượu, axeton, thủy ngân, nước).
\\item Ở $-45^\\circ\\text{C}$: vì $-45 < -38,83$ nên thủy ngân ở thể rắn; còn $-45 > %s > %s$ nên axeton và rượu ở thể lỏng.\\\\
Ở $-100^\\circ\\text{C}$: vì $-100 < -38,83$ và $-100 < %s$ nên thủy ngân và axeton ở thể rắn; còn $-100 > %s$ nên rượu vẫn ở thể lỏng.
\\end{enumEX}''' % (
        s_alc, s_ace, s_hg, t_alc, t_ace,
        s_alc, s_ace, s_hg,
        s_ace, s_alc, s_ace, s_alc
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
