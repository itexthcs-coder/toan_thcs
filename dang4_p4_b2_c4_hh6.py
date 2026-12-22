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

def bt_dang4_p4_b2_c4_hh6(self):
    m = random.randint(4, 10)
    n = random.randint(3, m - 1)
    d1 = 2 * m
    d2 = 2 * n
    dt = 2 * m * n
    cv1 = 2 * (d1 + n)
    cv2 = 2 * (d2 + m)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (-2,0); \\coordinate (B) at (0,1.2);\n'
        '\\coordinate (C) at (2,0); \\coordinate (D) at (0,-1.2);\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (A)--(C) (B)--(D);\n'
        '\\fill (A) circle (1pt) node[left] {$A$}; \\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$}; \\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (O) circle (1pt) node[below right] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho một hình thoi $ABCD$ bằng giấy có hai đường chéo $AC = %s\\text{ cm}$ và $BD = %s\\text{ cm}$ cắt nhau tại $O$ (như hình vẽ). Cắt hình thoi đó theo hai đường chéo $AC$ và $BD$ thành $4$ mảnh rồi ghép lại thành một hình chữ nhật. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao $4$ mảnh cắt ra đều là những tam giác vuông bằng nhau và tính độ dài hai cạnh góc vuông $OA, OB$ của mỗi tam giác đó.\n'
        '\\item Ta có thể ghép $4$ mảnh đó thành hình chữ nhật theo hai cách: Cách $1$ tạo hình chữ nhật có kích thước $AC \\times OB$; Cách $2$ tạo hình chữ nhật có kích thước $BD \\times OA$. Tính chu vi và diện tích hình chữ nhật ghép được theo cả hai cách.\n'
        '\\item Qua kết quả ở câu b), rút ra nhận xét về diện tích hình thoi $ABCD$ và so sánh chu vi của hai hình chữ nhật ghép được.\n'
        '\\end{enumEX}' % (d1, d2, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong hình thoi $ABCD$, hai đường chéo $AC$ và $BD$ vuông góc với nhau tại $O$ và cắt nhau tại trung điểm của mỗi đường nên $OA = OC = %s : 2 = %s\\text{ (cm)}$, $OB = OD = %s : 2 = %s\\text{ (cm)}$, cùng $\\widehat{AOB} = \\widehat{BOC} = \\widehat{COD} = \\widehat{DOA} = 90^\\circ$.\\\\\n'
        'Ngoài ra, bốn cạnh hình thoi đều bằng nhau ($AB = BC = CD = DA$), nên $4$ mảnh cắt ra là $4$ tam giác vuông bằng nhau có hai cạnh góc vuông lần lượt bằng $OA = %s\\text{ cm}$ và $OB = %s\\text{ cm}$.\n'
        '\\item \\textbf{Cách 1 (kích thước $AC \\times OB$):}\\\\\n'
        'Chiều dài hình chữ nhật là $AC = %s\\text{ cm}$, chiều rộng là $OB = %s\\text{ cm}$.\\\\\n'
        'Chu vi là: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$; diện tích là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '\\textbf{Cách 2 (kích thước $BD \\times OA$):}\\\\\n'
        'Hai kích thước là $BD = %s\\text{ cm}$ và $OA = %s\\text{ cm}$.\\\\\n'
        'Chu vi là: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$; diện tích là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Diện tích hình thoi $ABCD$ theo cả hai cách đều bằng $%s\\text{ cm}^2$ (tức bằng một nửa tích hai đường chéo).\\\\\n'
        'Còn chu vi hai hình chữ nhật ghép được khác nhau: $%s\\text{ cm} > %s\\text{ cm}$ (vì $AC > BD$ nên khi ghép dọc theo đường chéo dài thì hình chữ nhật thuôn dài hơn và có chu vi lớn hơn).\n'
        '\\end{enumEX}' % (d1, m, d2, n, m, n, d1, n, d1, n, cv1, d1, n, dt, d2, m, d2, m, cv2, d2, m, dt, dt, cv1, cv2)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
