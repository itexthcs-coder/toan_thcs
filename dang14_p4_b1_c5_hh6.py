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

def bt_dang14_p4_b1_c5_hh6(self):
    # Dạng 14: Biến đổi đối xứng tia qua hai đường thẳng cắt nhau vuông góc (TikZ)
    alpha = random.choice([20, 25, 30, 35, 40])
    zoy = 90 - alpha
    zoz1 = 180 - 2 * alpha
    zoz2 = 2 * alpha

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=0.9pt, dashed] (-2.6,0)--(2.6,0);\n'
        '\\draw[line width=0.9pt, dashed] (0,-2.1)--(0,2.1);\n'
        '\\node[below left] at (-2.4,0) {$x\'$};\n'
        '\\node[below right] at (2.4,0) {$x$};\n'
        '\\node[above left] at (0,1.9) {$y$};\n'
        '\\node[below left] at (0,-1.9) {$y\'$};\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt] (O)--(30:2.2) node[above right] {$z$};\n'
        '\\draw[line width=1pt] (O)--(150:2.2) node[above left] {$z_1$};\n'
        '\\draw[line width=1pt] (O)--(-30:2.2) node[below right] {$z_2$};\n'
        '\\draw[line width=1pt] (O)--(-150:2.2) node[below left] {$z_3$};\n'
        '\\fill (O) circle (1.2pt) node[below right] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hai đường thẳng $xx\'$ và $yy\'$ vuông góc với nhau tại $O$. Trong góc $\\widehat{xOy} = 90^\\circ$, vẽ tia $Oz$ sao cho $\\widehat{xOz} = %s^\\circ$. Gấp mặt phẳng theo trục $yy\'$, tia $Oz$ chồng khít lên tia $Oz_1$; gấp theo trục $xx\'$, tia $Oz$ chồng khít lên tia $Oz_2$ và tia $Oz_1$ chồng khít lên tia $Oz_3$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xác định số đo các góc $\\widehat{x\'Oz_1}$, $\\widehat{xOz_2}$ và $\\widehat{x\'Oz_3}$, giải thích vì sao đường thẳng $xx\'$ và đường thẳng $yy\'$ đều là trục đối xứng của hình gồm bốn tia $Oz, Oz_1, Oz_2, Oz_3$.\n'
        '\\item Tính số đo các góc $\\widehat{zOy}$, $\\widehat{zOz_1}$ và $\\widehat{zOz_2}$.\n'
        '\\item Cần chọn số đo $\\widehat{xOz}$ ban đầu bằng bao nhiêu độ để tia $Oz$ và tia $Oz_2$ vuông góc với nhau?\n'
        '\\end{enumEX}'
        % (alpha, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi gấp theo trục $yy\'$, tia $Ox$ trùng tia $Ox\'$ và tia $Oz$ trùng tia $Oz_1$ nên $\\widehat{x\'Oz_1} = \\widehat{xOz} = %s^\\circ$.\\\\\n'
        'Khi gấp theo trục $xx\'$, tia $Oz$ trùng tia $Oz_2$ và tia $Oz_1$ trùng tia $Oz_3$ nên $\\widehat{xOz_2} = \\widehat{xOz} = %s^\\circ$ và $\\widehat{x\'Oz_3} = \\widehat{x\'Oz_1} = %s^\\circ$.\\\\\n'
        'Do gấp theo $xx\'$ cặp tia $(Oz, Oz_2)$ và $(Oz_1, Oz_3)$ chồng khít lên nhau, còn gấp theo $yy\'$ cặp tia $(Oz, Oz_1)$ và $(Oz_2, Oz_3)$ chồng khít lên nhau, nên cả $xx\'$ và $yy\'$ đều là trục đối xứng của hình gồm $4$ tia trên.\n'
        '\\item Ta có $\\widehat{zOy} = 90^\\circ - \\widehat{xOz} = 90^\\circ - %s^\\circ = %s^\\circ$.\\\\\n'
        'Theo tính đối xứng qua $yy\'$, ta có $\\widehat{z_1Oy} = \\widehat{zOy} = %s^\\circ$, suy ra $\\widehat{zOz_1} = %s^\\circ + %s^\\circ = %s^\\circ$ (hoặc $180^\\circ - 2 \\cdot %s^\\circ = %s^\\circ$).\\\\\n'
        'Theo tính đối xứng qua $xx\'$, tia $Ox$ nằm giữa $Oz, Oz_2$ nên $\\widehat{zOz_2} = \\widehat{zOx} + \\widehat{xOz_2} = %s^\\circ + %s^\\circ = %s^\\circ$.\n'
        '\\item Muốn hai tia $Oz$ và $Oz_2$ vuông góc với nhau thì $\\widehat{zOz_2} = 90^\\circ$. Mà $\\widehat{zOz_2} = 2\\widehat{xOz}$, suy ra $\\widehat{xOz} = \\dfrac{90^\\circ}{2} = 45^\\circ$.\n'
        '\\end{enumEX}'
        % (alpha, alpha, alpha, alpha, zoy, zoy, zoy, zoy, zoz1, alpha, zoz1, alpha, alpha, zoz2)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
