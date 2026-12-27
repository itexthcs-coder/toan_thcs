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

def bt_dang9_p4_b2_c5_hh6(self):
    # Dạng 9: Ghép hai hình thang bằng nhau đối xứng qua trung điểm O của cạnh bên để suy ra công thức diện tích hình thang (TikZ)
    a = random.choice([6, 8, 10, 12])
    b = random.choice([12, 14, 16, 18])
    while b <= a:
        b = a + 6
    h = random.choice([4, 6, 8, 10])
    s_thang = ((a + b) * h) // 2
    s_hbh = 2 * s_thang

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (C) at (3.2,0);\n'
        '\\coordinate (B) at (2.4,2.2);\n'
        '\\coordinate (A) at (0.8,2.2);\n'
        '\\coordinate (O) at (2.8,1.1);\n'
        '\\coordinate (Dp) at (5.6,2.2);\n'
        '\\coordinate (Ap) at (4.8,0);\n'
        '\\fill[black!12] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (B)--(Dp)--(Ap)--(C);\n'
        '\\fill (O) circle (1.3pt) node[right=2pt] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (C) circle (1pt) node[below] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (Dp) circle (1pt) node[above right] {$D\'$};\n'
        '\\fill (Ap) circle (1pt) node[below right] {$A\'$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình thang $ABCD$ ($AB // CD$) có đáy nhỏ $AB = %s\\text{ cm}$, đáy lớn $CD = %s\\text{ cm}$, chiều cao $%s\\text{ cm}$ và $O$ là trung điểm cạnh bên $BC$. Quay hình thang $ABCD$ một nửa vòng quanh điểm $O$, ta được hình thang $A\'D\'CB$ ghép sát vào cạnh $BC$ tạo thành tứ giác $AD\'A\'D$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao tứ giác ghép được $AD\'A\'D$ là một hình bình hành nhận điểm $O$ làm tâm đối xứng.\n'
        '\\item Từ diện tích hình bình hành $AD\'A\'D$, hãy suy ra cách tính và tính giá trị diện tích hình thang $ABCD$.\n'
        '\\end{enumEX}'
        % (a, b, h, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi quay hình thang $ABCD$ một nửa vòng ($180^\\circ$) quanh trung điểm $O$ của cạnh $BC$, điểm $B$ đổi chỗ cho $C$, $A$ chuyển thành $A\'$ và $D$ chuyển thành $D\'$. Do đó cả hình ghép $AD\'A\'D$ chồng khít lên chính nó khi quay $180^\\circ$ quanh $O$, tức là nhận $O$ làm tâm đối xứng.\\\\\n'
        'Đồng thời $BD\' // CD$ và $BD\' = CD = %s\\text{ cm}$; vì $AB // CD$ nên $A, B, D\'$ thẳng hàng, tạo thành cạnh $AD\' = AB + BD\' = %s + %s = %s\\text{ cm}$. Tương tự $D, C, A\'$ thẳng hàng tạo cạnh $DA\' = DC + CA\' = %s + %s = %s\\text{ cm}$.\\\\\n'
        'Do hai cặp cạnh đối $AD\' // DA\'$ và $AD\' = DA\'$, $AD // D\'A\'$ nên $AD\'A\'D$ là hình bình hành.\n'
        '\\item Hình bình hành $AD\'A\'D$ có cạnh đáy dài $AD\' = %s + %s = %s\\text{ cm}$ và chiều cao chính bằng chiều cao hình thang là $%s\\text{ cm}$.\\\\\n'
        'Diện tích hình bình hành $AD\'A\'D$ là: $S_{AD\'A\'D} = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Vì hai hình thang $ABCD$ và $A\'D\'CB$ chồng khít lên nhau qua tâm $O$ nên có diện tích bằng nhau và tổng diện tích của chúng bằng diện tích hình bình hành $AD\'A\'D$.\\\\\n'
        'Do đó diện tích hình thang $ABCD$ bằng một nửa diện tích hình bình hành $AD\'A\'D$: $S_{ABCD} = \\dfrac{(%s + %s) \\cdot %s}{2} = \\dfrac{%s}{2} = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}'
        % (b, a, b, a + b, b, a, a + b, a, b, a + b, h, a + b, h, s_hbh, a, b, h, s_hbh, s_thang)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
