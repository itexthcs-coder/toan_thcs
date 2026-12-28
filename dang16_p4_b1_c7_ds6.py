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

def bt_dang16_p4_b1_c7_ds6(self):
    # Dạng 16 (Thực tế): Bảng nhiệt độ mùa đông tại 5 điểm trên thế giới (kèm TikZ nhiệt kế)
    t1 = -random.choice([45, 52, 64])       # /10 -> -4,5..-6,4
    t2 = -random.choice([125, 145, 185])    # /10 -> -12,5..-18,5 (Moscow)
    t3 = -random.choice([25, 35])           # /10 -> -2,5..-3,5 (in frac -t/10)
    t4 = random.choice([24, 38, 46])        # /10 -> +2,4..+4,6 (Tokyo)
    t5 = -random.choice([84, 96, 108])      # /10 -> -8,4..-10,8 (Oslo)

    s1, s2, s3, s4, s5 = (
        _fmt_dec_int_p10(t1, 1), _fmt_dec_int_p10(t2, 1),
        _fmt_dec_int_p10(t3, 1), _fmt_dec_int_p10(t4, 1), _fmt_dec_int_p10(t5, 1)
    )
    places = [
        ('Sa Pa', t1, '$%s$' % s1),
        ('Mát-xcơ-va', t2, '$%s$' % s2),
        ('Pha Đin', t3, '$\\dfrac{%s}{10}$' % t3),
        ('Tô-ky-ô', t4, '$%s$' % s4),
        ('Ô-xlô', t5, '$%s$' % s5)
    ]
    ranked = sorted(places, key=lambda p: p[1])

    noidungcauhoi = ('''Nhiệt độ trung bình ghi nhận vào sáng ngày 25 tháng 1 tại năm địa điểm được cho trong bảng sau:\\
\\begin{center}
\\begin{tabular}{|l|c|c|c|c|c|}
\\hline
\\textbf{Địa điểm} & Sa Pa & Mát-xcơ-va & Pha Đin & Tô-ky-ô & Ô-xlô \\\\
\\hline
\\textbf{Nhiệt độ ($^\\circ\\text{C}$)} & $%s$ & $%s$ & $\\dfrac{%s}{10}$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
\\begin{enumEX}[a)]{1}
\\item Đổi số đo dạng phân số thập phân sang số thập phân và cho biết có bao nhiêu địa điểm có nhiệt độ dưới $0^\\circ\\text{C}$.
\\item Sắp xếp tên năm địa điểm theo thứ tự từ lạnh nhất đến ấm nhất và tìm số đối của hai số đo nhiệt độ thấp nhất.
\\end{enumEX}''' % (s1, s2, t3, s4, s5))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Nhiệt độ tại Pha Đin là $\\dfrac{%s}{10} = %s^\\circ\\text{C}$.\\\\
Có $4$ địa điểm có nhiệt độ biểu diễn bằng số thập phân âm (dưới $0^\\circ\\text{C}$) là: Mát-xcơ-va, Ô-xlô, Sa Pa và Pha Đin.
\\item So sánh các số đo nhiệt độ: $%s < %s < %s < %s < %s$.\\\\
Thứ tự từ lạnh nhất đến ấm nhất là: %s.\\\\
Hai số đo nhiệt độ thấp nhất là $%s$ và $%s$, có số đối lần lượt là $%s$ và $%s$.
\\end{enumEX}''' % (
        t3, s3,
        _fmt_dec_int_p10(ranked[0][1], 1), _fmt_dec_int_p10(ranked[1][1], 1),
        _fmt_dec_int_p10(ranked[2][1], 1), _fmt_dec_int_p10(ranked[3][1], 1),
        _fmt_dec_int_p10(ranked[4][1], 1),
        ', '.join(p[0] for p in ranked),
        _fmt_dec_int_p10(ranked[0][1], 1), _fmt_dec_int_p10(ranked[1][1], 1),
        _fmt_dec_int_p10(-ranked[0][1], 1), _fmt_dec_int_p10(-ranked[1][1], 1)
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
