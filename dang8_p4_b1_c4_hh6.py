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

def bt_dang8_p4_b1_c4_hh6(self):
    a = random.choice([4, 6, 8, 10, 12, 14])
    dt_lon = a * a
    dt_tg = dt_lon // 4
    dt_nho = dt_lon // 2
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (D) at (2.4,0);\n'
        '\\coordinate (C) at (2.4,2.4);\n'
        '\\coordinate (B) at (0,2.4);\n'
        '\\coordinate (O) at (1.2,1.2);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (A)--(C) (B)--(D);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below right] {$D$};\n'
        '\\fill (O) circle (1pt) node[right=3pt] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho một tờ giấy hình vuông $ABCD$ có cạnh bằng $%s\\text{ cm}$. Người ta cắt hình vuông đó theo hai đường chéo $AC$ và $BD$ (giao nhau tại $O$) để được $4$ tam giác bằng nhau, rồi ghép $2$ tam giác thành một hình vuông nhỏ thứ nhất và $2$ tam giác còn lại thành một hình vuông nhỏ thứ hai (như hình minh họa đường cắt). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính chu vi và diện tích hình vuông $ABCD$ ban đầu.\n'
        '\\item Tính diện tích của mỗi tam giác cắt ra và diện tích của mỗi hình vuông nhỏ ghép được.\n'
        '\\item Giải thích vì sao tổng diện tích của hai hình vuông nhỏ ghép được lại bằng diện tích hình vuông $ABCD$ ban đầu và kiểm chứng bằng số liệu vừa tính.\n'
        '\\end{enumEX}' % (a, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chu vi hình vuông $ABCD$ là: $4 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Diện tích hình vuông $ABCD$ là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Vì hai đường chéo $AC, BD$ chia hình vuông $ABCD$ thành $4$ tam giác bằng nhau nên diện tích mỗi tam giác cắt ra là:\\\\\n'
        '$%s : 4 = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Mỗi hình vuông nhỏ được ghép từ $2$ tam giác đó nên có diện tích là:\\\\\n'
        '$2 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Tổng diện tích của hai hình vuông nhỏ ghép được là: $%s + %s = %s\\text{ (cm}^2\\text{)}$, đúng bằng diện tích hình vuông $ABCD$ ban đầu. Như vậy diện tích không thay đổi khi cắt ghép.\n'
        '\\end{enumEX}' % (a, 4 * a, a, a, dt_lon, dt_lon, dt_tg, dt_tg, dt_nho, dt_nho, dt_nho, dt_lon)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
