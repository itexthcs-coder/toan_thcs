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

def bt_dang6_p4_b2_c4_hh6(self):
    a = random.randint(3, 10)
    b = 3 * a
    ec = b - a
    cv_ht = 4 * a
    cv_ecdf = 2 * (a + ec)
    cv_abcd = 2 * (a + b)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.55, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=1, dotted] (0,0) grid (10,5);\n'
        '\\coordinate (A) at (1,3); \\coordinate (B) at (3,4);\n'
        '\\coordinate (C) at (9,1); \\coordinate (D) at (7,0);\n'
        '\\coordinate (E) at (5,3); \\coordinate (F) at (3,2);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (E)--(F);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$}; \\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$}; \\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (E) circle (1pt) node[above right] {$E$}; \\fill (F) circle (1pt) node[below left] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình bình hành $ABCD$ có $AB = %s\\text{ cm}, BC = %s\\text{ cm}$. Lấy điểm $E$ trên đoạn $BC$ và điểm $F$ trên đoạn $AD$ sao cho tứ giác $ABEF$ là hình thoi (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính độ dài các cạnh $BE, EF, AF$ và chu vi của hình thoi $ABEF$.\n'
        '\\item Giải thích vì sao tứ giác $ECDF$ là hình bình hành và tính chu vi của hình bình hành $ECDF$.\n'
        '\\item So sánh tổng chu vi của hai hình $ABEF$ và $ECDF$ với chu vi của hình bình hành $ABCD$ ban đầu, giải thích phần chênh lệch đó.\n'
        '\\end{enumEX}' % (a, b, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $ABEF$ là hình thoi nên bốn cạnh bằng nhau: $BE = EF = AF = AB = %s\\text{ cm}$.\\\\\n'
        'Chu vi hình thoi $ABEF$ là: $4 \\cdot %s = %s\\text{ (cm)}$.\n'
        '\\item Vì $ABCD$ là hình bình hành nên $BC // AD$, suy ra $EC // FD$.\\\\\n'
        'Lại có $ABEF$ là hình thoi nên $EF // AB$; mà $AB // CD$ (do $ABCD$ là hình bình hành) nên $EF // CD$.\\\\\n'
        'Tứ giác $ECDF$ có các cạnh đối song song ($EC // FD$ và $EF // CD$) nên $ECDF$ là hình bình hành.\\\\\n'
        'Ta có $EC = BC - BE = %s - %s = %s\\text{ (cm)}$ và $EF = %s\\text{ cm}$.\\\\\n'
        'Chu vi hình bình hành $ECDF$ là: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\n'
        '\\item Chu vi hình bình hành $ABCD$ là: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\\\\\n'
        'Tổng chu vi của $ABEF$ và $ECDF$ là: $%s + %s = %s\\text{ (cm)}$.\\\\\n'
        'Tổng chu vi hai hình nhỏ lớn hơn chu vi $ABCD$ đúng là: $%s - %s = %s = 2 \\cdot %s\\text{ (cm)}$ (chính bằng $2$ lần độ dài đoạn $EF$ được tính chung ở cả hai hình khi tách ra).\n'
        '\\end{enumEX}' % (
            a, a, cv_ht,
            b, a, ec, a,
            a, ec, cv_ecdf,
            a, b, cv_abcd,
            cv_ht, cv_ecdf, cv_ht + cv_ecdf,
            cv_ht + cv_ecdf, cv_abcd, 2 * a, a
        )
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
