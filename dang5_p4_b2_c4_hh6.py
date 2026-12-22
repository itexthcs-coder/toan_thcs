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

def bt_dang5_p4_b2_c4_hh6(self):
    a = random.randint(3, 12)
    cv_tc = 5 * a
    cv_thoi = 4 * a
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1.05, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (A) at (180:1.6); \\coordinate (B) at (120:1.6);\n'
        '\\coordinate (C) at (60:1.6); \\coordinate (D) at (0:1.6);\n'
        '\\coordinate (E) at (-60:1.6); \\coordinate (F) at (-120:1.6);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
        '\\draw[line width=1pt] (A)--(D) (B)--(E) (C)--(F);\n'
        '\\draw[line width=1pt] (A)--(C)--(E)--cycle (B)--(D)--(F)--cycle;\n'
        '\\fill (O) circle (1pt) node[below=4pt] {$O$};\n'
        '\\fill (A) circle (1pt) node[left] {$A$}; \\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$}; \\fill (D) circle (1pt) node[right] {$D$};\n'
        '\\fill (E) circle (1pt) node[below right] {$E$}; \\fill (F) circle (1pt) node[below left] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình lục giác đều $ABCDEF$ cạnh $%s\\text{ cm}$ có ba đường chéo chính cắt nhau tại $O$ và tất cả các đường chéo phụ như hình vẽ (Bài tập 4.12). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Kể tên tất cả các hình thang cân có đáy lớn là một đường chéo chính của lục giác đều $ABCDEF$ và tính chu vi của mỗi hình thang cân đó.\n'
        '\\item Kể tên tất cả các hình chữ nhật có bốn đỉnh là bốn đỉnh của hình lục giác đều $ABCDEF$.\n'
        '\\item Trong hình vẽ có bao nhiêu hình thoi tạo bởi đúng $2$ tam giác đều nhỏ kề nhau? Hãy liệt kê tên các hình thoi đó và tính chu vi của mỗi hình thoi.\n'
        '\\end{enumEX}' % (a, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Có tất cả $6$ hình thang cân có đáy lớn là đường chéo chính (mỗi hình là một nửa hình lục giác đều): $ABCD$, $BCDE$, $CDEF$, $DEFA$, $EFAB$ và $FABC$.\\\\\n'
        'Mỗi hình thang cân này có đáy nhỏ và hai cạnh bên đều bằng $%s\\text{ cm}$, đáy lớn (đường chéo chính) bằng $2 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Chu vi mỗi hình thang cân đó là: $%s + %s + %s + %s = %s\\text{ (cm)}$.\n'
        '\\item Có tất cả $3$ hình chữ nhật có bốn đỉnh là bốn đỉnh của lục giác đều: $ABDE$, $BCEF$ và $CDFA$.\n'
        '\\item Có tất cả $6$ hình thoi tạo bởi $2$ tam giác đều nhỏ kề nhau, gồm: $OABC$, $OBCD$, $OCDE$, $ODEF$, $OEFA$ và $OFAB$.\\\\\n'
        'Mỗi hình thoi này có $4$ cạnh đều bằng cạnh lục giác đều là $%s\\text{ cm}$, nên chu vi của mỗi hình thoi là: $4 \\cdot %s = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}' % (a, a, 2 * a, a, a, a, 2 * a, cv_tc, a, a, cv_thoi)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
