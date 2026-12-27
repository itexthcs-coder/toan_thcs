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

def bt_dang3_p4_b1_c5_hh6(self):
    # Dạng 3: Phân chia diện tích và tổng độ dài trên hình lục giác đều qua các trục đối xứng (TikZ)
    a = random.choice([4, 6, 8, 10])
    s_1_x2 = random.choice([7, 9, 11, 13, 15])  # dien tich 1 tam giac deu nho OAB = s_1_x2 / 2
    s_1 = Decimal(s_1_x2) / Decimal(2)
    s_6 = Decimal(6) * s_1
    s_nua = Decimal(3) * s_1
    s_2 = Decimal(2) * s_1
    tong_do_dai = 12 * a

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (A) at (120:1.7);\n'
        '\\coordinate (B) at (60:1.7);\n'
        '\\coordinate (C) at (0:1.7);\n'
        '\\coordinate (D) at (-60:1.7);\n'
        '\\coordinate (E) at (-120:1.7);\n'
        '\\coordinate (F) at (180:1.7);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
        '\\draw[line width=0.9pt, dashed] (A)--(D) (B)--(E) (C)--(F);\n'
        '\\fill (O) circle (1.2pt) node[below] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below right] {$D$};\n'
        '\\fill (E) circle (1pt) node[below left] {$E$};\n'
        '\\fill (F) circle (1pt) node[left] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình lục giác đều $ABCDEF$ tâm $O$ có độ dài cạnh bằng $%s\\text{ cm}$, được chia bởi ba đường chéo chính $AD, BE, CF$ thành $6$ tam giác đều nhỏ bằng nhau, mỗi tam giác đều nhỏ có diện tích là $%s\\text{ cm}^2$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê đầy đủ $6$ trục đối xứng của hình lục giác đều $ABCDEF$ và giải thích vì sao đường chéo phụ $AC$ không phải là trục đối xứng.\n'
        '\\item Tính diện tích hình thang cân $ABCD$, diện tích hình thoi $ABCO$ và tổng diện tích toàn bộ hình lục giác đều $ABCDEF$.\n'
        '\\item Tính tổng độ dài tất cả $6$ cạnh và $3$ đường chéo chính của hình lục giác đều $ABCDEF$ theo hai cách.\n'
        '\\end{enumEX}'
        % (a, fmt_num(s_1), tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hình lục giác đều $ABCDEF$ có $6$ trục đối xứng gồm:\\\\- $3$ đường thẳng chứa ba đường chéo chính: $AD$, $BE$, $CF$;\\\\- $3$ đường thẳng đi qua trung điểm các cặp cạnh đối diện: cặp $(AB, DE)$, cặp $(BC, EF)$ và cặp $(CD, FA)$.\\\\\n'
        'Đường thẳng $AC$ là đường chéo phụ, chia lục giác đều thành hai phần không bằng nhau (một bên là tam giác $ABC$ gồm $3$ đỉnh, bên kia là ngũ giác $ACDEF$ gồm $5$ đỉnh), nên khi gấp theo $AC$ hai phần không chồng khít lên nhau.\n'
        '\\item Hình thang cân $ABCD$ (một nửa lục giác) gồm $3$ tam giác đều nhỏ nên $S_{ABCD} = 3 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Hình thoi $ABCO$ gồm $2$ tam giác đều nhỏ ($OAB$ và $OBC$) nên $S_{ABCO} = 2 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Tổng diện tích lục giác đều $ABCDEF$ gồm $6$ tam giác nhỏ: $S_{ABCDEF} = 6 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item \\textbf{Cách 1:} Độ dài $6$ cạnh là $6 \\cdot %s = %s\\text{ cm}$. Mỗi đường chéo chính gấp đôi cạnh nên dài $2 \\cdot %s = %s\\text{ cm}$, tổng $3$ đường chéo chính là $3 \\cdot %s = %s\\text{ cm}$. Vậy tổng độ dài là $%s + %s = %s\\text{ (cm)}$.\\\\\n'
        '\\textbf{Cách 2:} Do có $6$ tam giác đều nhỏ bằng nhau cạnh $%s\\text{ cm}$ tạo thành lục giác (mỗi cạnh ngoài là $1$ cạnh nhỏ, mỗi đường chéo chính gồm $2$ đoạn bằng $%s\\text{ cm}$), tổng cộng có $6 + 3 \\cdot 2 = 12$ đoạn bằng nhau. Tổng độ dài bằng $12 \\cdot %s = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}'
        % (fmt_num(s_1), fmt_num(s_nua), fmt_num(s_1), fmt_num(s_2), fmt_num(s_1), fmt_num(s_6), a, 6 * a, a, 2 * a, 2 * a, 6 * a, 6 * a, 6 * a, tong_do_dai, a, a, a, tong_do_dai)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
