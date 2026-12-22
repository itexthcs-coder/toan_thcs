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

def bt_dang15_p4_b2_c4_hh6(self):
    a = random.randint(8, 16)
    b = random.randint(3, a - 2)
    h = a - b
    dt_hcn = a * b
    dt_hv = a * a
    dt_them = a * h
    cv_them = 2 * (a + h)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,3); \\coordinate (B) at (3,3);\n'
        '\\coordinate (C) at (3,1.2); \\coordinate (D) at (0,1.2);\n'
        '\\coordinate (E) at (3,0); \\coordinate (F) at (0,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (D)--(F)--(E)--(C);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$}; \\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$}; \\fill (D) circle (1pt) node[left] {$D$};\n'
        '\\fill (E) circle (1pt) node[below right] {$E$}; \\fill (F) circle (1pt) node[below left] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình chữ nhật $ABCD$ có chiều dài $AB = %s\\text{ cm}$ và chiều rộng $AD = %s\\text{ cm}$. Kéo dài hai cạnh $AD$ và $BC$ để ghép thêm một hình chữ nhật $DFEC$ tạo thành một hình vuông $ABEF$ cạnh $%s\\text{ cm}$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính diện tích của hình chữ nhật $ABCD$ và diện tích của hình vuông $ABEF$.\n'
        '\\item Tính diện tích của phần hình chữ nhật ghép thêm $DFEC$ theo hai cách khác nhau.\n'
        '\\item Tính chu vi của phần ghép thêm $DFEC$ và lập bảng tổng hợp các kết quả.\n'
        '\\end{enumEX}' % (a, b, a, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Diện tích hình chữ nhật $ABCD$ là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Diện tích hình vuông $ABEF$ là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item \\textbf{Cách 1 (lấy diện tích hình vuông trừ diện tích hình chữ nhật ban đầu):}\\\\\n'
        'Diện tích phần ghép thêm $DFEC$ là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '\\textbf{Cách 2 (tính trực tiếp qua hai kích thước):}\\\\\n'
        'Chiều rộng phần ghép thêm là $DF = AF - AD = %s - %s = %s\\text{ (cm)}$, chiều dài là $CD = AB = %s\\text{ cm}$.\\\\\n'
        'Diện tích phần ghép thêm $DFEC$ là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Chu vi hình chữ nhật $DFEC$ là: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\\\\\n'
        'Bảng tổng hợp kết quả:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|c|c|}\n'
        '\\hline\n'
        'Hình & $ABCD$ & $ABEF$ & $DFEC$ \\\\\n'
        '\\hline\n'
        'Diện tích ($\\text{cm}^2$) & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        'Chu vi ($\\text{cm}$) & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\end{enumEX}' % (
            a, b, dt_hcn, a, a, dt_hv,
            dt_hv, dt_hcn, dt_them,
            a, b, h, a, a, h, dt_them,
            a, h, cv_them,
            dt_hcn, dt_hv, dt_them,
            2 * (a + b), 4 * a, cv_them
        )
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
