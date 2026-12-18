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
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def bt_dang17_p4_b1_c10_hh7(self):
    combos = [
        (1.0, 20, 10, 5, 700),
        (1.2, 20, 10, 6, 760),
        (1.5, 25, 10, 6, 920),
        (2.0, 25, 10, 8, 1060)
    ]
    v_lit, c, a, b, s_tp = random.choice(combos)
    v_cm3 = int(round(v_lit * 1000))
    s_day = a * b
    sxq = 2 * (a + b) * c
    N = random.choice([1000, 2000, 5000])
    tot_cm2 = N * s_tp
    tot_m2 = tot_cm2 / 10000.0
    v_s = fmt_num(v_lit)
    tot_m2_s = fmt_num(tot_m2)

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.78, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (2.4,0);\n'
        '\\coordinate (D) at (3.2,0.8);\n'
        '\\coordinate (A) at (0.8,0.8);\n'
        '\\coordinate (B1) at (0,3.2);\n'
        '\\coordinate (C1) at (2.4,3.2);\n'
        '\\coordinate (D1) at (3.2,4.0);\n'
        '\\coordinate (A1) at (0.8,4.0);\n'
        '\\draw[line width=1pt] (B)--(C)--(D)--(D1)--(A1)--(B1)--cycle (B1)--(C1)--(D1) (C)--(C1);\n'
        '\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (A)--(A1);\n'
        '\\node[below] at (1.2,0) {$%s\\text{ cm}$};\n'
        '\\node[right] at (3.2,2.4) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(a), str(c))

    noidungcauhoi = (
        '''Một hộp sữa tươi dạng hình hộp chữ nhật có dung tích $%s$ lít, chiều cao $%s\\text{ cm}$ và chiều dài mặt đáy $%s\\text{ cm}$ (coi phần mép gấp vỏ hộp không đáng kể, như hình vẽ).
%s
\\begin{enumEX}[a)]{1}
\\item Tính chiều rộng mặt đáy của hộp sữa.
\\item Tính diện tích vật liệu dùng để làm một vỏ hộp sữa đó (theo $\\text{cm}^2$) và tính tổng diện tích vật liệu (theo $\\text{m}^2$) để sản xuất $%s$ vỏ hộp như vậy.
\\end{enumEX}'''
        % (v_s, str(c), str(a), tikz_code, str(N))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Đổi $%s$ lít $= %s\\text{ dm}^3 = %s\\text{ cm}^3$.\\\\
Diện tích mặt đáy của hộp sữa là $\\dfrac{%s}{%s} = %s\\text{ cm}^2$.\\\\
Chiều rộng mặt đáy hộp sữa là $b = \\dfrac{%s}{%s} = %s\\text{ cm}$.
\\item Diện tích xung quanh hộp sữa là $2(%s + %s) \\cdot %s = %s\\text{ cm}^2$.\\\\
Diện tích vật liệu làm một vỏ hộp (gồm $6$ mặt) là $%s + 2 \\cdot %s = %s\\text{ cm}^2$.\\\\
Tổng diện tích vật liệu để làm $%s$ vỏ hộp là $%s \\cdot %s = %s\\text{ cm}^2 = %s\\text{ m}^2$.
\\end{enumEX}'''
        % (v_s, v_s, str(v_cm3), str(v_cm3), str(c), str(s_day), str(s_day), str(a), str(b), str(a), str(b), str(c), str(sxq), str(sxq), str(s_day), str(s_tp), str(N), str(N), str(s_tp), str(tot_cm2), tot_m2_s)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
