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

def bt_dang11_p4_b5_c6_ds6(self):
    # Dạng 11: Hoàn thiện mô hình đoạn thẳng hai tầng cho hai bài toán phân số (TikZ)
    n1 = random.choice([4, 5])
    m1 = random.choice([2, 3])
    k1 = random.choice([10, 12, 15, 20])
    A_tot = n1 * k1
    X_part = m1 * k1

    n2 = random.choice([4, 5])
    m2 = random.choice([2, 3])
    k2 = random.choice([6, 9, 12, 15])
    part2 = m2 * k2
    Y_tot = n2 * k2

    ticks1 = '\n'.join('\\draw[line width=1pt] (%s,1.98) -- (%s,2.22);' % (round(i * 6.0 / n1, 2), round(i * 6.0 / n1, 2)) for i in range(n1 + 1))
    end1 = round(m1 * 6.0 / n1, 2)
    mid1 = round(end1 / 2.0, 2)

    ticks2 = '\n'.join('\\draw[line width=1pt] (%s,-0.12) -- (%s,0.12);' % (round(i * 6.0 / n2, 2), round(i * 6.0 / n2, 2)) for i in range(n2 + 1))
    end2 = round(m2 * 6.0 / n2, 2)
    mid2 = round(end2 / 2.0, 2)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\node[left] at (-0.2,2.1) {Mô hình 1:};\n'
        '\\draw[line width=1pt] (0,2.1) -- (6,2.1);\n'
        '%s\n'
        '\\draw[line width=0.8pt, dashed] (0,2.1) .. controls (1.5,2.9) and (4.5,2.9) .. (6,2.1);\n'
        '\\node[above] at (3,2.75) {$%s$};\n'
        '\\draw[line width=0.8pt, dashed] (0,2.1) .. controls (%s,1.4) and (%s,1.4) .. (%s,2.1);\n'
        '\\node[below] at (%s,1.5) {$X = ?$};\n'
        '\\node[left] at (-0.2,0) {Mô hình 2:};\n'
        '\\draw[line width=1pt] (0,0) -- (6,0);\n'
        '%s\n'
        '\\draw[line width=0.8pt, dashed] (0,0) .. controls (1.5,0.8) and (4.5,0.8) .. (6,0);\n'
        '\\node[above] at (3,0.65) {$Y = ?$};\n'
        '\\draw[line width=0.8pt, dashed] (0,0) .. controls (%s,-0.7) and (%s,-0.7) .. (%s,0);\n'
        '\\node[below] at (%s,-0.6) {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (
        ticks1, A_tot, round(end1 * 0.25, 2), round(end1 * 0.75, 2), end1, mid1,
        ticks2, round(end2 * 0.25, 2), round(end2 * 0.75, 2), end2, mid2, part2
    )

    noidungcauhoi = ('''Quan sát hai mô hình đoạn thẳng được chia thành các phần bằng nhau dưới đây:
%s
\\begin{enumEX}[a)]{1}
\\item Tìm các giá trị $X$ ở Mô hình 1 và $Y$ ở Mô hình 2.
\\item Tính tỉ số $X : Y$ và hiệu $Y - X$.
\\end{enumEX}''' % tikz)

    ratio_xy = Fraction(X_part, Y_tot)
    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Ở Mô hình 1, cả đoạn có giá trị $%s$ được chia làm $%s$ phần bằng nhau, còn $X$ chiếm $%s$ phần nên:\\\\
$X = %s \\cdot \\dfrac{%s}{%s} = %s$.\\\\
Ở Mô hình 2, đoạn $%s$ gồm $%s$ phần trong tổng số $%s$ phần bằng nhau, nên cả đoạn $Y$ là:\\\\
$Y = %s : \\dfrac{%s}{%s} = %s$.
\\item Tỉ số $X : Y = %s : %s = %s$ và hiệu $Y - X = %s - %s = %s$.
\\end{enumEX}''' % (
        A_tot, n1, m1, A_tot, m1, n1, X_part,
        part2, m2, n2, part2, m2, n2, Y_tot,
        X_part, Y_tot, fmt_num(ratio_xy), Y_tot, X_part, Y_tot - X_part
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
