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

def bt_dang6_p4_b2_c5_hh6(self):
    # Dạng 6: Hoàn thiện đường gấp khúc trên lưới ô vuông để vừa có trục đối xứng d1 vừa có tâm đối xứng O (TikZ)
    k = random.choice([1, 2, 3, 4])
    p_quad = 6 * k
    p_full = 24 * k
    s_quad = 6 * k * k
    s_full = 24 * k * k

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.6, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=1cm, gray!40, very thin] (-4,-3) grid (4,3);\n'
        '\\draw[line width=0.9pt, dashed] (-4,0)--(4,0) node[right] {$d_1$};\n'
        '\\draw[line width=0.9pt, dashed] (0,-3)--(0,3) node[above] {$d_2$};\n'
        '\\draw[line width=1.4pt] (0,2)--(2,2)--(2,1)--(3,1)--(3,0);\n'
        '\\fill (0,0) circle (1.5pt) node[below left] {$O$};\n'
        '\\fill (0,2) circle (1.2pt) node[above left] {$A$};\n'
        '\\fill (2,2) circle (1.2pt) node[above right] {$B$};\n'
        '\\fill (2,1) circle (1.2pt) node[below left] {$C$};\n'
        '\\fill (3,1) circle (1.2pt) node[above right] {$D$};\n'
        '\\fill (3,0) circle (1.2pt) node[below right] {$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Trên lưới ô vuông có mỗi ô vuông nhỏ cạnh bằng $%s\\text{ cm}$, cho đường gấp khúc $ABCDE$ và hai đường thẳng vuông góc $d_1, d_2$ cắt nhau tại $O$ (như hình vẽ). Bạn An muốn vẽ thêm các đoạn thẳng nối tiếp để thu được một hình khép kín nhận $d_1$ làm trục đối xứng và nhận $O$ làm tâm đối xứng. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao đường thẳng $d_2$ cũng bắt buộc phải là trục đối xứng của hình khép kín thu được, và cho biết hình khép kín gồm tất cả bao nhiêu cạnh góc vuông (đỉnh)?\n'
        '\\item Tính chu vi và diện tích của hình khép kín hoàn chỉnh đó.\n'
        '\\end{enumEX}'
        % (k, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi lấy đối xứng đường gấp khúc $ABCDE$ qua trục $d_1$, ta thu được phần đối xứng ở góc phần tư phía dưới bên phải; khi tiếp tục quay cả hai phần đó một nửa vòng quanh tâm $O$, ta thu được hai phần còn lại ở nửa bên trái.\\\\\n'
        'Khi đó nửa bên trái và nửa bên phải hoàn toàn đối xứng nhau qua đường thẳng $d_2$, tức $d_2$ cũng là trục đối xứng của hình hoàn chỉnh.\\\\\n'
        'Đường gấp khúc $ABCDE$ đi theo các đoạn: $A(0,2) \\to B(2,2) \\to C(2,1) \\to D(3,1) \\to E(3,0)$. Khi nối đối xứng qua $d_1, d_2$, điểm $A$ và $E$ nằm trên cạnh thẳng không tạo thành đỉnh góc vuông, còn mỗi góc phần tư có $3$ đỉnh gấp khúc ($B, C, D$), nên cả hình chữ thập bậc thang khép kín có $4 \\cdot 3 = 12$ đỉnh.\n'
        '\\item Độ dài đường gấp khúc $ABCDE$ gồm $AB + BC + CD + DE = 2 + 1 + 1 + 1 = 5$ cạnh ô vuông, có độ dài bằng $%s\\text{ cm}$.\\\\\n'
        'Chu vi của hình khép kín hoàn chỉnh gồm $4$ phần bằng nhau nên có độ dài: $4 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Phần diện tích ở một góc phần tư gồm một hình chữ nhật $2 \\times 2$ ô vuông ($4$ ô) và một hình chữ nhật $1 \\times 1$ ô vuông ($1$ ô), tổng cộng $4 + 1 = 5$ ô vuông, có diện tích $5 \\cdot %s^2 = %s\\text{ cm}^2$.\\\\\n'
        'Vậy diện tích cả hình khép kín gồm $4 \\cdot 5 = 20$ ô vuông, bằng: $20 \\cdot %s^2 = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}'
        % (5 * k, 5 * k, 20 * k, k, 5 * k * k, k, 20 * k * k)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
