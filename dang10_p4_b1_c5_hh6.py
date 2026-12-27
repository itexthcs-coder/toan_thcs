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

def bt_dang10_p4_b1_c5_hh6(self):
    # Dạng 10: Phân tích trục đối xứng chung của hai hình phẳng lồng đồng tâm (TikZ)
    a = random.choice([10, 12, 14, 16])
    b = random.choice([6, 8])
    while b >= a:
        b = 6
    c = random.choice([4, 6])
    while c >= b:
        c = 4

    s_hcn = a * b
    s_hv = c * c
    s_con = s_hcn - s_hv

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (-2.7,1.5);\n'
        '\\coordinate (B) at (2.7,1.5);\n'
        '\\coordinate (C) at (2.7,-1.5);\n'
        '\\coordinate (D) at (-2.7,-1.5);\n'
        '\\coordinate (M) at (-0.9,0.9);\n'
        '\\coordinate (N) at (0.9,0.9);\n'
        '\\coordinate (P) at (0.9,-0.9);\n'
        '\\coordinate (Q) at (-0.9,-0.9);\n'
        '\\coordinate (O) at (0,0);\n'
        '\\fill[black!15] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\fill[white] (M)--(N)--(P)--(Q)--cycle;\n'
        '\\draw[line width=1pt] (M)--(N)--(P)--(Q)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (-3.0,0)--(3.0,0) node[right] {$d_1$};\n'
        '\\draw[line width=0.8pt, dashed] (0,-1.8)--(0,1.8) node[above] {$d_2$};\n'
        '\\fill (O) circle (1pt) node[below right] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (M) circle (1pt) node[above left] {$M$};\n'
        '\\fill (N) circle (1pt) node[above right] {$N$};\n'
        '\\fill (P) circle (1pt) node[below right] {$P$};\n'
        '\\fill (Q) circle (1pt) node[below left] {$Q$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình chữ nhật $ABCD$ kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ có hai trục đối xứng $d_1, d_2$ cắt nhau tại $O$. Ở chính giữa hình chữ nhật, đặt một hình vuông $MNPQ$ cạnh $%s\\text{ cm}$ cùng tâm $O$ và có các cạnh tương ứng song song với các cạnh của $ABCD$ tạo thành phần hình vành chữ nhật tô xám $(H)$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xác định số trục đối xứng của riêng hình chữ nhật $ABCD$, của riêng hình vuông $MNPQ$ và của toàn bộ phần tô xám $(H)$. Giải thích vì sao $MP$ và $NQ$ là trục đối xứng của hình vuông $MNPQ$ nhưng không phải trục đối xứng của $(H)$.\n'
        '\\item Tính diện tích phần tô xám $(H)$ và diện tích của mỗi phần khi đường thẳng $d_1$ chia hình $(H)$ thành hai nửa.\n'
        '\\item Để phần tô xám $(H)$ có $4$ trục đối xứng mà vẫn giữ nguyên hai trục $d_1, d_2$ thì cần thay đổi kích thước cạnh dài $AB$ thành bao nhiêu xăng-ti-mét? Khi đó diện tích phần tô xám mới bằng bao nhiêu?\n'
        '\\end{enumEX}'
        % (a, b, c, tikz)
    )

    dt_nua_h = fmt_num(Decimal(s_con) / Decimal(2))
    s_moi = b * b - s_hv

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Riêng hình chữ nhật $ABCD$ ($%s\\text{ cm} \\neq %s\\text{ cm}$) có $2$ trục đối xứng là $d_1, d_2$.\\\\\n'
        'Riêng hình vuông $MNPQ$ có $4$ trục đối xứng là $d_1, d_2$ và hai đường chéo $MP, NQ$.\\\\\n'
        'Cả hai đường $d_1, d_2$ đều là trục đối xứng chung nên hình tô xám $(H)$ có đúng $2$ trục đối xứng là $d_1$ và $d_2$.\\\\\n'
        'Khi gấp hình theo đường chéo $MP$ của hình vuông, vì $AB > BC$ nên hình chữ nhật $ABCD$ không chồng khít lên chính nó; do đó $MP$ và $NQ$ không phải trục đối xứng của $(H)$.\n'
        '\\item Diện tích hình chữ nhật $ABCD$ là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Diện tích hình vuông $MNPQ$ là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Diện tích phần tô xám $(H)$ là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Vì $d_1$ là trục đối xứng chia $(H)$ thành hai phần chồng khít bằng nhau nên diện tích mỗi nửa bằng $\\dfrac{%s}{2} = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Muốn hình $(H)$ có $4$ trục đối xứng thì hình chữ nhật $ABCD$ bên ngoài phải trở thành hình vuông có cạnh bằng $BC = %s\\text{ cm}$, tức là cần điều chỉnh cạnh $AB$ từ $%s\\text{ cm}$ về thành $%s\\text{ cm}$.\\\\\n'
        'Khi đó diện tích phần tô xám mới bằng: $%s^2 - %s^2 = %s - %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}'
        % (a, b, a, b, s_hcn, c, c, s_hv, s_hcn, s_hv, s_con, s_con, dt_nua_h, b, a, b, b, c, b * b, s_hv, s_moi)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
