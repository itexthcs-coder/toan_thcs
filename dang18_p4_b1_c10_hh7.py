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

def bt_dang18_p4_b1_c10_hh7(self):
    combos = [
        (2.0, 1.5, 0.8, 120, 60, 1.2),
        (2.0, 1.2, 0.5, 60, 60, 1.0),
        (2.5, 1.6, 0.5, 100, 140, 1.2),
        (2.5, 1.2, 0.8, 120, 105, 1.5)
    ]
    a, b, h1, n1, n2, H = random.choice(combos)
    v1_lit = 20 * n1
    v1_m3 = v1_lit / 1000.0
    tot_n = n1 + n2
    tot_lit = 20 * tot_n
    tot_m3 = tot_lit / 1000.0
    sxq = 2 * (a + b) * H

    a_s = fmt_num(a)
    b_s = fmt_num(b)
    h1_s = fmt_num(h1)
    H_s = fmt_num(H)
    v1m_s = fmt_num(v1_m3)
    tm_s = fmt_num(tot_m3)
    sxq_s = fmt_num(sxq)

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.78, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (D) at (5.4,1.0);\n'
        '\\coordinate (A) at (1.0,1.0);\n'
        '\\coordinate (B1) at (0,2.6);\n'
        '\\coordinate (C1) at (4.4,2.6);\n'
        '\\coordinate (D1) at (5.4,3.6);\n'
        '\\coordinate (A1) at (1.0,3.6);\n'
        '\\draw[line width=1pt] (B)--(C)--(D)--(D1)--(A1)--(B1)--cycle (B1)--(C1)--(D1) (C)--(C1);\n'
        '\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (A)--(A1);\n'
        '\\draw[line width=0.8pt, dashed] (0,1.4)--(4.4,1.4)--(5.4,2.4);\n'
        '\\node[below] at (2.2,0) {$%s\\text{ m}$};\n'
        '\\node[left] at (0,0.7) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (a_s, h1_s)

    noidungcauhoi = (
        '''Một bể nước dạng hình hộp chữ nhật có chiều dài $%s\\text{ m}$. Lúc đầu bể không có nước; sau khi đổ vào bể $%s$ thùng nước, mỗi thùng chứa $20$ lít nước thì mực nước của bể dâng cao $%s\\text{ m}$ (như hình vẽ).
%s
\\begin{enumEX}[a)]{1}
\\item Tính chiều rộng của bể nước.
\\item Người ta đổ thêm $%s$ thùng nước cùng loại nữa thì nước vừa đầy bể. Hỏi bể cao bao nhiêu mét và có diện tích xung quanh bằng bao nhiêu $\\text{m}^2$?
\\end{enumEX}'''
        % (a_s, str(n1), h1_s, tikz_code, str(n2))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Lượng nước đổ vào lần đầu là $%s \\cdot 20 = %s$ lít $= %s\\text{ dm}^3 = %s\\text{ m}^3$.\\\\
Chiều rộng của bể nước là $b = \\dfrac{%s}{%s \\cdot %s} = %s\\text{ m}$.
\\item Tổng số thùng nước đổ đầy bể là $%s + %s = %s$ (thùng), tương ứng thể tích $%s \\cdot 20 = %s$ lít $= %s\\text{ m}^3$.\\\\
Chiều cao của bể nước là $H = \\dfrac{%s}{%s \\cdot %s} = %s\\text{ m}$.\\\\
Diện tích xung quanh của bể nước là $S_{\\text{xq}} = 2(%s + %s) \\cdot %s = %s\\text{ m}^2$.
\\end{enumEX}'''
        % (str(n1), str(v1_lit), str(v1_lit), v1m_s, v1m_s, a_s, h1_s, b_s, str(n1), str(n2), str(tot_n), str(tot_n), str(tot_lit), tm_s, tm_s, a_s, b_s, H_s, a_s, b_s, H_s, sxq_s)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
