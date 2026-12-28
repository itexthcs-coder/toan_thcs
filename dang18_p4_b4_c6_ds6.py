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

def _fmt_raw_frac(p, q):
    return '\\dfrac{%s}{%s}' % (p, q)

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

def bt_dang18_p4_b4_c6_ds6(self):
    # Dạng 18 (Ứng dụng): Công thức làm bánh điều chỉnh tỉ lệ nguyên liệu và giới hạn số bánh
    while True:
        n1 = random.choice([6, 8, 9, 10, 12])
        flour = Fraction(random.choice([3, 4, 5]), random.choice([2, 4, 5]))
        sugar = Fraction(random.choice([2, 3, 5, 7]), random.choice([3, 4, 6]))
        n2 = random.choice([i for i in [4, 6, 8, 9, 15] if i != n1])
        if flour.denominator > 1 and sugar.denominator > 1 and flour != sugar:
            one_flour = flour / n1
            one_sugar = sugar / n1
            need_flour = one_flour * n2
            need_sugar = one_sugar * n2
            have_flour = Fraction(random.choice([5, 7, 9]), random.choice([2, 3]))
            if have_flour > one_flour * 3:
                max_cakes = int(have_flour // one_flour)
                break

    noidungcauhoi = ('''Theo một công thức làm bánh, để làm $%s$ chiếc bánh cùng loại cần $%s\\text{ kg}$ bột mì và $%s$ cốc đường.
\\begin{enumEX}[a)]{1}
\\item Hỏi để làm $%s$ chiếc bánh loại đó thì cần bao nhiêu kilôgam bột mì và bao nhiêu cốc đường?
\\item Nếu nhà bếp chỉ còn $%s\\text{ kg}$ bột mì (và có đủ đường) thì làm được nhiều nhất bao nhiêu chiếc bánh theo đúng công thức trên?
\\end{enumEX}''' % (
        n1, fmt_num(flour), fmt_num(sugar),
        n2, fmt_num(have_flour)
    ))

    ratio_cakes = Fraction(n2, n1)
    q_max = have_flour / one_flour
    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Lượng bột mì cần để làm $1$ chiếc bánh là $%s : %s = %s$ ($\\text{kg}$), nên làm $%s$ chiếc bánh cần:\\\\
$%s \\cdot %s = %s$ ($\\text{kg}$).\\\\
Lượng đường cần để làm $1$ chiếc bánh là $%s : %s = %s$ (cốc), nên làm $%s$ chiếc bánh cần:\\\\
$%s \\cdot %s = %s$ (cốc).
\\item Với $%s\\text{ kg}$ bột mì, tỉ lệ số chiếc bánh làm được là:\\\\
$%s : %s = %s$ (chiếc).\\\\
Vậy có thể làm được nhiều nhất $%s$ chiếc bánh.
\\end{enumEX}''' % (
        fmt_num(flour), n1, fmt_num(one_flour), n2, fmt_num(one_flour), n2, fmt_num(need_flour),
        fmt_num(sugar), n1, fmt_num(one_sugar), n2, fmt_num(one_sugar), n2, fmt_num(need_sugar),
        fmt_num(have_flour), fmt_num(have_flour), fmt_num(one_flour), fmt_num(q_max), max_cakes
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
