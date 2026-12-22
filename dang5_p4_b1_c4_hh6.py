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

def bt_dang5_p4_b1_c4_hh6(self):
    a = random.randint(4, 15)
    cv = 6 * a
    dcc = 2 * a
    tong_dcc = 3 * dcc
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1.05, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (A) at (180:1.7);\n'
        '\\coordinate (B) at (120:1.7);\n'
        '\\coordinate (C) at (60:1.7);\n'
        '\\coordinate (D) at (0:1.7);\n'
        '\\coordinate (E) at (-60:1.7);\n'
        '\\coordinate (F) at (-120:1.7);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
        '\\draw[line width=1pt] (A)--(D) (B)--(E) (C)--(F);\n'
        '\\draw[line width=1pt] (A)--(C)--(E)--cycle;\n'
        '\\draw[line width=1pt] (B)--(D)--(F)--cycle;\n'
        '\\fill (O) circle (1pt) node[below=4pt] {$O$};\n'
        '\\fill (A) circle (1pt) node[left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$};\n'
        '\\fill (D) circle (1pt) node[right] {$D$};\n'
        '\\fill (E) circle (1pt) node[below right] {$E$};\n'
        '\\fill (F) circle (1pt) node[below left] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình lục giác đều $ABCDEF$ có chu vi bằng $%s\\text{ cm}$. Vẽ ba đường chéo chính cắt nhau tại $O$ và tất cả các đường chéo phụ như hình dưới đây. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính độ dài mỗi cạnh của hình lục giác đều $ABCDEF$ và giải thích vì sao $AD = 2 \\cdot AB$.\n'
        '\\item Tính tổng độ dài ba đường chéo chính $AD + BE + CF$.\n'
        '\\item Kể tên các đường chéo phụ và liệt kê tất cả các hình tam giác đều có trong hình vẽ.\n'
        '\\end{enumEX}' % (cv, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hình lục giác đều $ABCDEF$ có $6$ cạnh bằng nhau nên độ dài mỗi cạnh là: $AB = %s : 6 = %s\\text{ (cm)}$.\\\\\n'
        'Ba đường chéo chính chia hình lục giác đều thành $6$ tam giác đều giống nhau là $OAB, OBC, OCD, ODE, OEF, OFA$. Do đó $OA = AB$ và $OD = CD = AB$.\\\\\n'
        'Vì $O$ nằm trên đường chéo chính $AD$ nên $AD = OA + OD = AB + AB = 2 \\cdot AB = 2 \\cdot %s = %s\\text{ (cm)}$.\n'
        '\\item Ba đường chéo chính của hình lục giác đều bằng nhau nên $AD = BE = CF = %s\\text{ cm}$.\\\\\n'
        'Tổng độ dài ba đường chéo chính là: $%s + %s + %s = %s\\text{ (cm)}$.\n'
        '\\item Các đường chéo phụ của hình lục giác đều $ABCDEF$ là $AC, BD, CE, DF, EA, FB$.\\\\\n'
        'Có tất cả $8$ hình tam giác đều trong hình vẽ, gồm:\\\\\n'
        '- $6$ tam giác đều nhỏ: $OAB, OBC, OCD, ODE, OEF, OFA$.\\\\\n'
        '- $2$ tam giác đều lớn tạo bởi các đường chéo phụ: $ACE$ và $BDF$.\n'
        '\\end{enumEX}' % (cv, a, a, dcc, dcc, dcc, dcc, dcc, tong_dcc)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
