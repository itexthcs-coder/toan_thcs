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

def bt_dang14_p4_b2_c5_hh6(self):
    # Dạng 14: Xác định tâm đối xứng O và hoàn thiện hình bình hành từ hai đoạn thẳng đối xứng trên lưới ô vuông (TikZ)
    k = random.choice([1, 2, 3, 4])
    # A(-3,2), B(1,2) va C(3,-2), D(-1,-2). AB = 4k, h = 4k -> S = 16*k^2.
    ab = 4 * k
    h = 4 * k
    s_abcd = 16 * k * k
    s_oab = 4 * k * k

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.62, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=1cm, gray!40, very thin] (-4,-3) grid (4,3);\n'
        '\\draw[line width=1.3pt] (-3,2)--(1,2) (3,-2)--(-1,-2);\n'
        '\\fill (-3,2) circle (1.5pt) node[above left] {$A$};\n'
        '\\fill (1,2) circle (1.5pt) node[above right] {$B$};\n'
        '\\fill (3,-2) circle (1.5pt) node[below right] {$C$};\n'
        '\\fill (-1,-2) circle (1.5pt) node[below left] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Trên lưới ô vuông có mỗi ô vuông nhỏ cạnh bằng $%s\\text{ cm}$, cho hai đoạn thẳng nằm ngang $AB$ và $CD$ đối xứng nhau qua một điểm $O$ chưa được đánh dấu (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy nêu cách xác định tâm đối xứng $O$ trên lưới ô vuông và mô tả chính xác vị trí của $O$ so với điểm $A$ và điểm $B$.\n'
        '\\item Nếu nối thêm hai đoạn thẳng $AD$ và $BC$, ta thu được tứ giác $ABCD$ là hình gì? Tính diện tích tứ giác $ABCD$ và diện tích tam giác $OAB$.\n'
        '\\end{enumEX}'
        % (k, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì hai đoạn thẳng $AB$ và $CD$ đối xứng nhau qua $O$ (với $A$ ở bên trái trên tương ứng với $C$ ở bên phải dưới, và $B$ tương ứng với $D$), nên $O$ là trung điểm chung của $AC$ và $BD$.\\\\\n'
        '\\textbf{Cách xác định $O$:} Vẽ đoạn thẳng $AC$ và đoạn thẳng $BD$, giao điểm của hai đoạn thẳng này chính là tâm đối xứng $O$ (trùng với một nút lưới ở hàng chính giữa trên hình vẽ).\\\\\n'
        'Đếm số ô trên lưới, điểm $O$ nằm cách điểm $A$ sang bên phải $3$ ô và xuống dưới $2$ ô; đồng thời nằm cách điểm $B$ sang bên trái $1$ ô và xuống dưới $2$ ô.\n'
        '\\item Tứ giác $ABCD$ có hai đường chéo $AC$ và $BD$ cắt nhau tại trung điểm $O$ của mỗi đường (hoặc nhận $O$ làm tâm đối xứng), nên $ABCD$ là \\textbf{hình bình hành} (không phải hình chữ nhật vì $AD$ nằm xiên, không vuông góc với $AB$).\\\\\n'
        'Độ dài cạnh đáy $AB = 4 \\cdot %s = %s\\text{ (cm)}$, chiều cao từ $AB$ xuống $CD$ là $4 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Diện tích hình bình hành $ABCD$ là: $S_{ABCD} = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Tam giác $OAB$ có đáy $AB = %s\\text{ cm}$ và chiều cao từ $O$ xuống $AB$ là $2 \\cdot %s = %s\\text{ cm}$, nên diện tích là: $S_{\\triangle OAB} = \\dfrac{%s \\cdot %s}{2} = %s\\text{ (cm}^2\\text{)}$ (bằng $\\dfrac{1}{4} S_{ABCD}$).\n'
        '\\end{enumEX}'
        % (k, ab, k, h, ab, h, s_abcd, ab, k, 2 * k, ab, 2 * k, s_oab)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
