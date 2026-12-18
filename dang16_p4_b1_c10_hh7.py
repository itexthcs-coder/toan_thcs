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

def bt_dang16_p4_b1_c10_hh7(self):
    a = random.choice([3, 4, 5])
    b = random.choice([2, 3])
    while b >= a:
        a = 4
        b = 2
    c_val = random.choice([1.5, 2.0, 2.5])
    h1_val = 1.0 if c_val == 1.5 else 1.2
    gia = random.choice([20, 25, 30])
    s_xq = 2 * (a + b) * c_val
    tien = int(round(s_xq * gia))
    v_max_m3 = a * b * c_val
    v_max_lit = int(round(v_max_m3 * 1000))
    v_h1_m3 = a * b * h1_val
    v_h1_lit = int(round(v_h1_m3 * 1000))

    c_s = fmt_num(c_val)
    h1_s = fmt_num(h1_val)
    sxq_s = fmt_num(s_xq)

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.78, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.2,0);\n'
        '\\coordinate (D) at (5.4,1.1);\n'
        '\\coordinate (A) at (1.2,1.1);\n'
        '\\coordinate (B1) at (0,2.2);\n'
        '\\coordinate (C1) at (4.2,2.2);\n'
        '\\coordinate (D1) at (5.4,3.3);\n'
        '\\coordinate (A1) at (1.2,3.3);\n'
        '\\draw[line width=1pt] (B)--(C)--(D)--(D1)--(A1)--(B1)--cycle (B1)--(C1)--(D1) (C)--(C1);\n'
        '\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (A)--(A1);\n'
        '\\node[below] at (2.1,0) {$%s\\text{ m}$};\n'
        '\\node[below right] at (4.8,0.55) {$%s\\text{ m}$};\n'
        '\\node[right] at (5.4,2.2) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(a), str(b), c_s)

    noidungcauhoi = (
        '''Một bể nước không nắp dạng hình hộp chữ nhật có kích thước dài $%s\\text{ m}$, rộng $%s\\text{ m}$ và cao $%s\\text{ m}$ (như hình vẽ, coi bề dày thành bể không đáng kể).
%s
\\begin{enumEX}[a)]{1}
\\item Bác thợ thuê sơn bốn mặt xung quanh bên ngoài thành bể với giá $%s$ nghìn đồng$/\\text{m}^2$. Tính diện tích cần sơn và số tiền công phải trả.
\\item Tính dung tích chứa tối đa của bể nước theo đơn vị lít và tính lượng nước trong bể khi mực nước cao $%s\\text{ m}$.
\\end{enumEX}'''
        % (str(a), str(b), c_s, tikz_code, str(gia), h1_s)
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Diện tích xung quanh bốn mặt ngoài thành bể là $S_{\\text{xq}} = 2(%s + %s) \\cdot %s = %s\\text{ m}^2$.\\\\
Số tiền công bác thợ phải trả là $%s \\cdot %s = %s$ (nghìn đồng).
\\item Dung tích tối đa của bể là $V = %s \\cdot %s \\cdot %s = %s\\text{ m}^3 = %s$ lít.\\\\
Khi mực nước cao $%s\\text{ m}$ thì lượng nước trong bể là $%s \\cdot %s \\cdot %s = %s\\text{ m}^3 = %s$ lít.
\\end{enumEX}'''
        % (str(a), str(b), c_s, sxq_s, sxq_s, str(gia), str(tien), str(a), str(b), c_s, fmt_num(v_max_m3), str(v_max_lit), h1_s, str(a), str(b), h1_s, fmt_num(v_h1_m3), str(v_h1_lit))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
