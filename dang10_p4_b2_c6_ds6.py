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

def bt_dang10_p4_b2_c6_ds6(self):
    # Dạng 10: So sánh các phân số lớn bằng phương pháp phần bù tới 1 và tách hỗn số (phần hơn 1)
    ms1 = sorted(random.sample([19, 25, 37, 45, 58, 73, 99, 105], 3))
    k1 = random.choice([2, 3, 4])
    while any(k1 >= m for m in ms1):
        k1 = 2
    list1 = [(m - k1, m) for m in ms1]

    ms2 = sorted(random.sample([17, 23, 31, 43, 61, 89], 3))
    k2 = random.choice([2, 3])
    list2 = [(m + k2, m) for m in ms2]

    d1 = list1[:]
    random.shuffle(d1)
    d2 = list2[:]
    random.shuffle(d2)

    noidungcauhoi = ('''Không cần quy đồng mẫu số, hãy trình bày lập luận so sánh và sắp xếp theo thứ tự tăng dần các phân số trong mỗi nhóm sau:
\\begin{enumEX}[a)]{1}
\\item Nhóm 1 (dùng phần bù tới $1$): $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$.
\\item Nhóm 2 (dùng hỗn số dương): $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$.
\\end{enumEX}''' % (
        d1[0][0], d1[0][1], d1[1][0], d1[1][1], d1[2][0], d1[2][1],
        d2[0][0], d2[0][1], d2[1][0], d2[1][1], d2[2][0], d2[2][1]
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Xét phần bù tới $1$ của mỗi phân số trong Nhóm 1:\\\\
$1 - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$; $1 - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$; $1 - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Ba phân số phần bù đều dương và có cùng tử số $%s$, nên phân số nào có mẫu nhỏ hơn thì giá trị lớn hơn:\\\\
$\\dfrac{%s}{%s} > \\dfrac{%s}{%s} > \\dfrac{%s}{%s}$.\\\\
Phân số nào có phần bù tới $1$ lớn hơn thì phân số đó nhỏ hơn, do đó thứ tự tăng dần là:\\\\
$\\dfrac{%s}{%s} < \\dfrac{%s}{%s} < \\dfrac{%s}{%s}$.
\\item Viết các phân số ở Nhóm 2 dưới dạng hỗn số dương:\\\\
$\\dfrac{%s}{%s} = 1 + \\dfrac{%s}{%s} = 1\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s} = 1\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s} = 1\\dfrac{%s}{%s}$.\\\\
Cả ba hỗn số đều có phần nguyên bằng $1$, còn các phần phân số có cùng tử số $%s$ thỏa mãn $\\dfrac{%s}{%s} < \\dfrac{%s}{%s} < \\dfrac{%s}{%s}$.\\\\
Vậy thứ tự tăng dần là:\\\\
$\\dfrac{%s}{%s} < \\dfrac{%s}{%s} < \\dfrac{%s}{%s}$.
\\end{enumEX}''' % (
        list1[0][0], list1[0][1], k1, list1[0][1],
        list1[1][0], list1[1][1], k1, list1[1][1],
        list1[2][0], list1[2][1], k1, list1[2][1],
        k1,
        k1, ms1[0], k1, ms1[1], k1, ms1[2],
        list1[0][0], list1[0][1], list1[1][0], list1[1][1], list1[2][0], list1[2][1],
        list2[0][0], list2[0][1], k2, list2[0][1], k2, list2[0][1],
        list2[1][0], list2[1][1], k2, list2[1][1],
        list2[2][0], list2[2][1], k2, list2[2][1],
        k2, k2, ms2[2], k2, ms2[1], k2, ms2[0],
        list2[2][0], list2[2][1], list2[1][0], list2[1][1], list2[0][0], list2[0][1]
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
