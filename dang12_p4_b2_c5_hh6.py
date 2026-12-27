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

def bt_dang12_p4_b2_c5_hh6(self):
    # Dạng 12: Hai hình vuông đồng tâm O tạo 4 hình thang cân đối xứng, tính diện tích theo 2 cách (TikZ)
    a = random.choice([10, 12, 14, 16, 18])
    b = random.choice([4, 6, 8])
    while b >= a - 1:
        b = 4
    h_dec = Decimal(a - b) / Decimal(2)
    s_ring = a * a - b * b
    s_1trap = Decimal(s_ring) / Decimal(4)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (-1.7,1.7);\n'
        '\\coordinate (B) at (1.7,1.7);\n'
        '\\coordinate (C) at (1.7,-1.7);\n'
        '\\coordinate (D) at (-1.7,-1.7);\n'
        '\\coordinate (M) at (-0.8,0.8);\n'
        '\\coordinate (N) at (0.8,0.8);\n'
        '\\coordinate (P) at (0.8,-0.8);\n'
        '\\coordinate (Q) at (-0.8,-0.8);\n'
        '\\fill[black!14] (A)--(B)--(N)--(M)--cycle;\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (M)--(N)--(P)--(Q)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (A)--(C) (B)--(D);\n'
        '\\fill (0,0) circle (1pt) node[below] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (M) circle (1pt) node[above left=-1pt] {$M$};\n'
        '\\fill (N) circle (1pt) node[above right=-1pt] {$N$};\n'
        '\\fill (P) circle (1pt) node[below right=-1pt] {$P$};\n'
        '\\fill (Q) circle (1pt) node[below left=-1pt] {$Q$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hai hình vuông đồng tâm đối xứng $O$: hình vuông ngoài $ABCD$ cạnh $%s\\text{ cm}$ và hình vuông trong $MNPQ$ cạnh $%s\\text{ cm}$ có các cạnh song song tương ứng và hai đường chéo cùng đi qua $O$ chia phần viền giữa hai hình vuông thành $4$ hình thang cân bằng nhau (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Cho biết toàn bộ hình vẽ có tâm đối xứng $O$ và bao nhiêu trục đối xứng? Giải thích vì sao $4$ hình thang cân xung quanh có diện tích bằng nhau.\n'
        '\\item Tính diện tích của hình thang cân tô xám $ABNM$ theo hai cách khác nhau.\n'
        '\\end{enumEX}'
        % (a, b, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Toàn bộ hình vẽ nhận $O$ làm tâm đối xứng và có $4$ trục đối xứng chung của hai hình vuông đồng tâm (gồm hai đường thẳng chứa hai đường chéo $AC, BD$ và hai đường thẳng đi qua $O$ vuông góc với các cặp cạnh đối).\\\\\n'
        'Khi quay hình vẽ liên tiếp các góc $90^\\circ$ quanh tâm $O$ (hoặc gấp theo $4$ trục đối xứng), bốn hình thang cân $ABNM, BCPN, CDQP, DAMQ$ chồng khít lên nhau, nên diện tích của chúng đều bằng nhau.\n'
        '\\item \\textbf{Cách 1 (Lấy hiệu diện tích hai hình vuông rồi chia $4$):}\\\\\n'
        'Diện tích phần viền nằm giữa hai hình vuông là: $%s^2 - %s^2 = %s - %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Do $4$ hình thang cân bằng nhau nên diện tích hình thang cân $ABNM$ là: $\\dfrac{%s}{4} = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '\\textbf{Cách 2 (Tính trực tiếp theo công thức diện tích hình thang):}\\\\\n'
        'Chiều cao của hình thang cân $ABNM$ là: $h = \\dfrac{%s - %s}{2} = %s\\text{ (cm)}$.\\\\\n'
        'Diện tích hình thang cân $ABNM$ là: $\\dfrac{(%s + %s) \\cdot %s}{2} = \\dfrac{%s \\cdot %s}{2} = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}'
        % (a, b, a * a, b * b, s_ring, s_ring, fmt_num(s_1trap), a, b, fmt_num(h_dec), a, b, fmt_num(h_dec), a + b, fmt_num(h_dec), fmt_num(s_1trap))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
