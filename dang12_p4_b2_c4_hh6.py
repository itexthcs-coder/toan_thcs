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

def bt_dang12_p4_b2_c4_hh6(self):
    a = random.randint(4, 10)
    b = random.randint(2, a - 1)
    cv_ngoai = 5 * a + 2 * b
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (-1.5,0); \\coordinate (C) at (1.5,0); \\coordinate (O) at (0,0);\n'
        '\\coordinate (B) at (0.75,1.299); \\coordinate (A) at (-0.75,1.299);\n'
        '\\coordinate (E) at (1.5,-1.2); \\coordinate (F) at (-1.5,-1.2);\n'
        '\\draw[line width=1pt] (D)--(A)--(B)--(C)--(E)--(F)--cycle;\n'
        '\\draw[line width=1pt, dashed] (D)--(C) (O)--(A) (O)--(B);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$}; \\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$}; \\fill (D) circle (1pt) node[left] {$D$};\n'
        '\\fill (E) circle (1pt) node[below right] {$E$}; \\fill (F) circle (1pt) node[below left] {$F$};\n'
        '\\fill (O) circle (1pt) node[below left=1pt] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình thang cân $ABCD$ được ghép bởi $3$ tam giác đều $OAD, OAB, OBC$ có cạnh bằng $%s\\text{ cm}$ (với $O$ là trung điểm $DC$). Ở phía dưới cạnh $DC$ dựng hình chữ nhật $DCEF$ có $CE = DF = %s\\text{ cm}$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính độ dài đáy lớn $DC$ của hình thang cân và cho biết hình chữ nhật $DCEF$ có kích thước bao nhiêu.\n'
        '\\item Tính số đo các góc $\\widehat{ABC}$, $\\widehat{BCD}$ và góc $\\widehat{BCE}$ của đa giác $ABCEFD$.\n'
        '\\item Tính chu vi đường viền ngoài cùng $ABCEFD$ của toàn bộ hình ghép.\n'
        '\\end{enumEX}' % (a, b, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $OAD$ và $OBC$ là các tam giác đều cạnh $%s\\text{ cm}$ nên $DO = OC = %s\\text{ cm}$, suy ra đáy lớn $DC = DO + OC = 2 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Hình chữ nhật $DCEF$ có hai kích thước là $DC = %s\\text{ cm}$ và $CE = %s\\text{ cm}$.\n'
        '\\item Trong các tam giác đều, mỗi góc bằng $60^\\circ$ nên:\\\\\n'
        '- $\\widehat{ABC} = \\widehat{ABO} + \\widehat{OBC} = 60^\\circ + 60^\\circ = 120^\\circ$.\\\\\n'
        '- $\\widehat{BCD} = 60^\\circ$.\\\\\n'
        'Trong hình chữ nhật $DCEF$, $\\widehat{DCE} = 90^\\circ$. Do tia $CD$ nằm giữa hai tia $CB$ và $CE$ nên:\\\\\n'
        '$\\widehat{BCE} = \\widehat{BCD} + \\widehat{DCE} = 60^\\circ + 90^\\circ = 150^\\circ$.\n'
        '\\item Đường viền ngoài cùng gồm: $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$, $CE = %s\\text{ cm}$, $EF = DC = %s\\text{ cm}$, $FD = %s\\text{ cm}$ và $DA = %s\\text{ cm}$.\\\\\n'
        'Chu vi đường viền ngoài là: $%s + %s + %s + %s + %s + %s = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}' % (a, a, a, 2 * a, 2 * a, b, a, a, b, 2 * a, b, a, a, a, b, 2 * a, b, a, cv_ngoai)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
