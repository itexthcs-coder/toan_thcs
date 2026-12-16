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
        if val.numerator < 0:
            return '-\\dfrac{%s}{%s}' % (abs(val.numerator), val.denominator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def fmt_set(vals):
    return '\\{' + '; '.join(fmt_num(v) for v in vals) + '\\}'

def bt_dang17_p4_b2_c8_ds7(self):
    # Dạng 17 (Ứng dụng thực tế): Sân chơi hình chữ nhật chia 4 khu bằng nhau (có hình TikZ hình chữ nhật)
    a_cm = random.choice([4, 6, 8])
    b_cm = random.choice([2, 3])
    k_zone = random.choice([1, 2, 3, 4])
    tikz = ('\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,2.4);\n'
            '\\coordinate (B) at (4.8,2.4);\n'
            '\\coordinate (C) at (4.8,0);\n'
            '\\coordinate (D) at (0,0);\n'
            '\\coordinate (M) at (2.4,2.4);\n'
            '\\coordinate (N) at (2.4,0);\n'
            '\\coordinate (P) at (0,1.2);\n'
            '\\coordinate (Q) at (4.8,1.2);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (M)--(N) (P)--(Q);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\node at (1.2,1.8) {Khu $1$};\n'
            '\\node at (3.6,1.8) {Khu $2$};\n'
            '\\node at (1.2,0.6) {Khu $3$};\n'
            '\\node at (3.6,0.6) {Khu $4$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}')

    noidungcauhoi = ('Một bảng trò chơi hình chữ nhật $ABCD$ có kích thước $%s\\text{ dm} \\times %s\\text{ dm}$ được chia thành $4$ ô hình chữ nhật nhỏ hoàn toàn bằng nhau (Khu $1; 2; 3; 4$) như hình vẽ. Người chơi tung một đồng xu nhỏ rơi ngẫu nhiên vào bên trong bảng (giả sử đồng xu không rơi lên vạch chia).\n%s\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Tính xác suất để đồng xu rơi vào Khu $%s$ và giải thích.\n'
                     '\\item Nếu quy định Khu $1$ và Khu $2$ thuộc vùng "An toàn", Khu $3$ và Khu $4$ thuộc vùng "Thử thách", hai biến cố đồng xu rơi vào vùng "An toàn" và vùng "Thử thách" có đồng khả năng không? Tính xác suất của mỗi biến cố.\n'
                     '\\end{enumEX}' % (a_cm, b_cm, tikz, k_zone))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Vì $4$ khu vực là $4$ hình chữ nhật có diện tích bằng nhau nên khả năng đồng xu rơi vào mỗi khu vực là như nhau ($4$ biến cố đồng khả năng) và luôn rơi vào duy nhất một trong $4$ khu vực. Do đó xác suất rơi vào Khu $%s$ bằng $\\dfrac{1}{4}$.\n'
               '\\item Vùng "An toàn" (gồm Khu $1$ và Khu $2$) và vùng "Thử thách" (gồm Khu $3$ và Khu $4$) có diện tích bằng nhau (mỗi vùng bằng một nửa bảng hình chữ nhật $ABCD$), nên hai biến cố đồng khả năng và luôn xảy ra duy nhất một trong hai vùng. Vậy xác suất mỗi biến cố bằng $\\dfrac{1}{2}$.\n'
               '\\end{enumEX}' % k_zone)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
