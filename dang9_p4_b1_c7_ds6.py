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

def bt_dang9_p4_b1_c7_ds6(self):
    # Dạng 9: Tìm chữ số x thỏa mãn bất đẳng thức kết hợp điều kiện chia hết cho 3
    ip = random.choice([2, 4, 5, 7, 8])
    # x in {0..9}, -ip,x4 > -(m/20) -> e.g. let range allow 3..4 values of x, and filter by (ip + x + 4) % 3 == 0!
    # Pick right bound = -(ip*100 + d_lim*10 + 2)/100 where d_lim in [4, 5, 6]
    # Wait: -ip,x4 > -ip, d_lim 2 <=> ip,x4 < ip, d_lim 2 -> x < d_lim (if d_lim=6, x in {0,1,2,3,4,5})!
    # Pick left bound? Or just condition: -ip,x4 > -(m/20) and -ip,x4 < -ip,15 (so x in {2,3,4,5}) -> let's pick m such that -m/20 = -ip,55 or -ip,65!
    # Check: if -ip,65 < -ip,x4 < -ip,15 -> ip,15 < ip,x4 < ip,65 -> x in {2, 3, 4, 5, 6}! (6: ip,64 < ip,65!)
    # Check divisibility by 3 of integer formed by digits (or x itself div by 3 -> only 3 and 6 in {2,3,4,5,6}! Wait: even cleaner, x is even and prime -> x = 2, or x div by 3 and odd -> x = 3!)
    # Wait let's make range -ip,55 < -ip,x4 < -ip,15 -> ip,15 < ip,x4 < ip,55 -> x in {2, 3, 4, 5}!
    # In {2, 3, 4, 5}: ONLY x = 3 is divisible by 3!
    m20 = ip * 20 + 11 # -(m20)/20 = -(ip*100 + 55)/100 = -ip,55
    s_lo = '-%s,55' % ip
    s_hi = '-%s,15' % ip
    ans_x = 3
    s_ans = '-%s,%s4' % (ip, ans_x)
    fr_ans = Fraction(-(ip * 100 + ans_x * 10 + 4), 100)

    noidungcauhoi = ('''Tìm chữ số $x$ ($0 \\le x \\le 9$) biết rằng:
\\begin{enumEX}[a)]{1}
\\item Số thập phân âm $-%s,x4$ thỏa mãn bất đẳng thức kép $\\dfrac{-%s}{20} < -%s,x4 < %s$.
\\item Trong các giá trị tìm được ở câu a), chọn giá trị $x$ chia hết cho $3$, sau đó viết số thập phân tương ứng dưới dạng phân số thập phân và phân số tối giản.
\\end{enumEX}''' % (ip, m20, ip, s_hi))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đổi $\\dfrac{-%s}{20} = \\dfrac{-%s}{100} = %s$. Bất đẳng thức trở thành $%s < -%s,x4 < %s$.\\\\
Đổi sang so sánh hai số đối dương: $%s < %s,x4 < %s$.\\\\
Thử lần lượt các chữ số $x \\in \\{0;\\;1;\\;\\ldots;\\;9\\}$ ta được $x \\in \\{2;\\;3;\\;4;\\;5\\}$.
\\item Trong các chữ số $2;\\;3;\\;4;\\;5$, chỉ có $x = 3$ chia hết cho $3$.\\\\
Khi đó số thập phân là $%s$. Ta có $%s = \\dfrac{-%s34}{100} = \\dfrac{%s}{%s}$.
\\end{enumEX}''' % (
        m20, m20 * 5, s_lo, s_lo, ip, s_hi, s_hi[1:], ip, s_lo[1:],
        s_ans, s_ans, ip, fr_ans.numerator, fr_ans.denominator
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
