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

def bt_dang7_p4_b1_c5_hh6(self):
    # Dạng 7: Phân tích hình thang cân chia bởi hai đường cao đối xứng qua trục MN (TikZ)
    ab = random.choice([6, 8, 10])
    de = random.choice([2, 3, 4])
    cd = ab + 2 * de
    h = random.choice([4, 5, 6])
    ad = random.choice([5, 6, 7])
    while ad <= h:
        ad = h + 2

    cv_htc = ab + cd + 2 * ad
    dt_hcn = ab * h
    dt_1_tg = Decimal(de * h) / Decimal(2)
    dt_2_tg = de * h
    dt_htc = ((ab + cd) * h) // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (E) at (1.2,0);\n'
        '\\coordinate (N) at (2.6,0);\n'
        '\\coordinate (F) at (4.0,0);\n'
        '\\coordinate (C) at (5.2,0);\n'
        '\\coordinate (B) at (4.0,2.2);\n'
        '\\coordinate (M) at (2.6,2.2);\n'
        '\\coordinate (A) at (1.2,2.2);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=0.8pt] (A)--(E) (B)--(F);\n'
        '\\draw[line width=0.9pt, dashed] (2.6,-0.3)--(2.6,2.6) node[above] {$d$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (E) circle (1pt) node[below] {$E$};\n'
        '\\fill (F) circle (1pt) node[below] {$F$};\n'
        '\\fill (M) circle (1pt) node[above right] {$M$};\n'
        '\\fill (N) circle (1pt) node[below right] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình thang cân $ABCD$ ($AB // CD$, $AB < CD$) có trục đối xứng $d$ đi qua trung điểm $M$ của $AB$ và trung điểm $N$ của $CD$. Kẻ hai đường cao $AE$ và $BF$ xuống cạnh đáy $CD$ (như hình vẽ). Biết $AB = %s\\text{ cm}$, $CD = %s\\text{ cm}$, chiều cao $AE = %s\\text{ cm}$ và cạnh bên $AD = %s\\text{ cm}$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bằng cách gấp hình theo trục đối xứng $d$, hãy giải thích vì sao $DE = CF$ và $AD = BC$.\n'
        '\\item Tính độ dài đoạn thẳng $DE$ và chu vi hình thang cân $ABCD$.\n'
        '\\item Tính diện tích hình chữ nhật $ABFE$, diện tích mỗi tam giác vuông $ADE, BCF$ và kiểm tra lại diện tích hình thang cân $ABCD$ theo hai cách.\n'
        '\\end{enumEX}'
        % (ab, cd, h, ad, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi gấp hình thang cân $ABCD$ theo trục đối xứng $d$:\\\\\n'
        '- Đỉnh $A$ trùng khít đỉnh $B$ và đỉnh $D$ trùng khít đỉnh $C$, nên cạnh bên $AD$ chồng khít lên cạnh bên $BC \\Rightarrow AD = BC$.\\\\\n'
        '- Hai đường vuông góc $AE$ và $BF$ lần lượt hạ từ $A$ và $B$ xuống $CD$ cũng chồng khít lên nhau, nên điểm $E$ trùng khít điểm $F \\Rightarrow DE = CF$.\n'
        '\\item Vì $ABFE$ là hình chữ nhật nên $EF = AB = %s\\text{ cm}$.\\\\\n'
        'Mặt khác $DE + EF + FC = CD$ và $DE = FC$ nên: $DE = \\dfrac{CD - EF}{2} = \\dfrac{%s - %s}{2} = %s\\text{ (cm)}$.\\\\\n'
        'Chu vi hình thang cân $ABCD$ là: $%s + %s + 2 \\cdot %s = %s\\text{ (cm)}$.\n'
        '\\item Diện tích hình chữ nhật $ABFE$ là: $S_{ABFE} = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Diện tích mỗi tam giác vuông $ADE$ (và $BCF$) là: $S_{\\Delta ADE} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '\\textbf{Tính diện tích hình thang cân $ABCD$ theo hai cách:}\\\\\n'
        '- Cách 1 (cộng diện tích $3$ phần): $S_{ABCD} = %s + 2 \\cdot %s = %s + %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '- Cách 2 (dùng công thức hình thang): $S_{ABCD} = \\dfrac{(%s + %s) \\cdot %s}{2} = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}'
        % (ab, cd, ab, de, ab, cd, ad, cv_htc, ab, h, dt_hcn, de, h, fmt_num(dt_1_tg), dt_hcn, fmt_num(dt_1_tg), dt_hcn, dt_2_tg, dt_htc, ab, cd, h, dt_htc)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
