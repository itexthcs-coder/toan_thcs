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

def bt_dang10_p4_b5_c6_ds6(self):
    # Dạng 10: Quy đồng tìm quy luật dãy phân số, viết hai phân số kế tiếp và tính tổng 6 số hạng (6.49)
    M = random.choice([30, 40, 60])
    while True:
        u1 = random.choice([5, 6, 8, 9, 10])
        step = random.choice([-3, -4, -5])
        nums = [u1 + i * step for i in range(6)]
        fracs = [Fraction(v, M) for v in nums]
        dens = [f.denominator for f in fracs[:4]]
        if len(set(dens)) >= 3 and math.lcm(*dens) == M:
            tot6 = sum(fracs)
            break

    seq_tex = ';\\;'.join(fmt_num(f) for f in fracs[:4])
    noidungcauhoi = ('''Cho bốn phân số đầu tiên của một dãy sắp xếp theo quy luật:
$%s;\\;\\ldots$.
\\begin{enumEX}[a)]{1}
\\item Quy đồng mẫu số các phân số đã cho với mẫu chung dương nhỏ nhất để tìm quy luật, rồi viết tiếp hai phân số kế tiếp dưới dạng tối giản.
\\item Tính tổng của tất cả $6$ phân số đầu tiên trong dãy trên.
\\end{enumEX}''' % seq_tex)

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Ta có $\\text{BCNN}(%s) = %s$. Quy đồng bốn phân số đầu tiên về mẫu $%s$ ta được:\\\\
$\\dfrac{%s}{%s};\\;\\dfrac{%s}{%s};\\;\\dfrac{%s}{%s};\\;\\dfrac{%s}{%s}$.\\\\
Quy luật của dãy là: mỗi phân số kể từ số hạng thứ hai bằng phân số đứng ngay trước cộng thêm $\\dfrac{%s}{%s}$.\\\\
Hai phân số kế tiếp là $\\dfrac{%s}{%s} = %s$ và $\\dfrac{%s}{%s} = %s$.
\\item Tổng của $6$ phân số đầu tiên trong dãy là:\\\\
$\\dfrac{%s + %s + %s + %s + (%s) + (%s)}{%s} = \\dfrac{%s}{%s} = %s$.
\\end{enumEX}''' % (
        ', '.join(str(d) for d in dens), M, M,
        nums[0], M, nums[1], M, nums[2], M, nums[3], M,
        step, M,
        nums[4], M, fmt_num(fracs[4]), nums[5], M, fmt_num(fracs[5]),
        nums[0], nums[1], nums[2], nums[3], nums[4], nums[5], M, sum(nums), M, fmt_num(tot6)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
