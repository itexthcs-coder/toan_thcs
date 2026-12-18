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

def bt_dang20_p4_b1_c10_hh7(self):
    combos = [
        (6, 3.0, 18, 0.5, 2.5),
        (6, 3.0, 36, 1.0, 2.0),
        (5, 2.0, 25, 1.0, 2.0),
        (8, 4.0, 32, 0.5, 3.5),
        (8, 3.0, 48, 0.75, 4.25),
        (5, 2.5, 30, 1.2, 1.3)
    ]
    a, h1, N, dh, gap = random.choice(combos)
    v_water = a * a * h1
    h1_s = fmt_num(h1)
    dh_s = fmt_num(dh)
    h2_s = fmt_num(h1 + dh)
    gap_s = fmt_num(gap)

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.78, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (2.8,0);\n'
        '\\coordinate (D) at (3.8,1.0);\n'
        '\\coordinate (A) at (1.0,1.0);\n'
        '\\coordinate (B1) at (0,2.8);\n'
        '\\coordinate (C1) at (2.8,2.8);\n'
        '\\coordinate (D1) at (3.8,3.8);\n'
        '\\coordinate (A1) at (1.0,3.8);\n'
        '\\draw[line width=1pt] (B)--(C)--(D)--(D1)--(A1)--(B1)--cycle (B1)--(C1)--(D1) (C)--(C1);\n'
        '\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (A)--(A1);\n'
        '\\draw[line width=0.8pt, dashed] (0,1.4)--(2.8,1.4)--(3.8,2.4);\n'
        '\\node[below] at (1.4,0) {$%s\\text{ dm}$};\n'
        '\\node[left] at (0,0.7) {$%s\\text{ dm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(a), h1_s)

    noidungcauhoi = (
        '''Một cái thùng hình lập phương cạnh $%s\\text{ dm}$ đang chứa nước có độ sâu $%s\\text{ dm}$ (như hình vẽ). Người ta thả $%s$ viên gạch đặc dạng hình hộp chữ nhật kích thước $2\\text{ dm} \\times 1\\text{ dm} \\times 0,5\\text{ dm}$ vào thùng (giả sử toàn bộ gạch ngập hoàn toàn trong nước và hút nước không đáng kể).
%s
\\begin{enumEX}[a)]{1}
\\item Tính lượng nước ban đầu trong thùng (theo lít) và tổng thể tích của $%s$ viên gạch thả vào.
\\item Tính chiều cao mực nước dâng thêm và cho biết sau khi thả gạch, nước trong thùng còn cách miệng thùng bao nhiêu đêximét?
\\end{enumEX}'''
        % (str(a), h1_s, str(N), tikz_code, str(N))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Thể tích nước ban đầu trong thùng là $%s \\cdot %s \\cdot %s = %s\\text{ dm}^3 = %s$ lít.\\\\
Thể tích của mỗi viên gạch là $2 \\cdot 1 \\cdot 0,5 = 1\\text{ dm}^3$, nên tổng thể tích của $%s$ viên gạch là $%s\\text{ dm}^3$.
\\item Diện tích đáy thùng là $%s^2 = %s\\text{ dm}^2$.\\\\
Chiều cao mực nước dâng thêm là $\\Delta h = \\dfrac{%s}{%s} = %s\\text{ dm}$.\\\\
Độ cao mực nước sau khi thả gạch là $%s + %s = %s\\text{ dm}$.\\\\
Vậy nước trong thùng còn cách miệng thùng là $%s - %s = %s\\text{ dm}$.
\\end{enumEX}'''
        % (str(a), str(a), h1_s, fmt_num(v_water), fmt_num(v_water), str(N), str(N), str(a), str(a * a), str(N), str(a * a), dh_s, h1_s, dh_s, h2_s, str(a), h2_s, gap_s)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
