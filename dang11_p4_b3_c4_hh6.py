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
        s = format((Decimal(val.numerator) / Decimal(val.denominator)).normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val)


def fmt_int(n):
    return format(int(n), ',').replace(',', '\\,')


def pack_essay(noidungcauhoi, loigiai):
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

def bt_dang11_p4_b3_c4_hh6(self):
    a = randint(4, 14)
    d = 2 * a
    cv_hcn = 2 * (d + a)
    s_hcn = d * a

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (3.2,1.6);\n'
        '\\draw[line width=1pt, dashed] (1.6,0)--(1.6,1.6) (0,0)--(1.6,1.6) (1.6,1.6)--(3.2,0);\n'
        '\\node[below] at (1.6,0) {$%s\\text{ cm}$};\n'
        '\\node[left] at (0,0.8) {$%s\\text{ cm}$};\n'
        '\\draw[line width=1pt, ->] (3.7,0.8)--(4.5,0.8);\n'
        '\\draw[line width=1pt] (6.1,0)--(7.2,1.1)--(6.1,2.2)--(5.0,1.1)--cycle;\n'
        '\\draw[line width=1pt, dashed] (5.0,1.1)--(7.2,1.1) (6.1,0)--(6.1,2.2);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (d, a)
    )

    noidungcauhoi = (
        'Cho một tấm bìa hình chữ nhật có chiều rộng bằng $%s\\text{ cm}$ và chiều dài gấp đôi chiều rộng (bằng $%s\\text{ cm}$).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính chu vi và diện tích của tấm bìa hình chữ nhật đó.\n'
        '\\item Hãy trình bày cách cắt tấm bìa hình chữ nhật này thành $4$ tam giác vuông bằng nhau rồi ghép lại thành một hình vuông duy nhất (theo gợi ý các đường nét đứt trong hình vẽ) và tính diện tích của hình vuông ghép được.\n'
        '\\end{enumEX}\n%s' % (a, d, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chu vi tấm bìa hình chữ nhật là: $C = 2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\\\\\n'
        'Diện tích tấm bìa hình chữ nhật là: $S = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Cách cắt và ghép hình:\\\\\n'
        '- Bước 1: Chia đôi hình chữ nhật theo trung điểm hai cạnh dài (đoạn nét đứt thẳng đứng) để được hai hình vuông bằng nhau cạnh $%s\\text{ cm}$.\\\\\n'
        '- Bước 2: Cắt mỗi hình vuông theo một đường chéo để tạo thành $4$ tam giác vuông cân bằng nhau, mỗi tam giác có hai cạnh góc vuông dài $%s\\text{ cm}$.\\\\\n'
        '- Bước 3: Ghép $4$ tam giác vuông đó chung đỉnh góc vuông tại tâm và đặt các cạnh góc vuông sát vào nhau (như hình bên phải), khi đó $4$ cạnh huyền bằng nhau tạo thành $4$ cạnh của một hình vuông duy nhất.\\\\\n'
        'Vì diện tích không thay đổi khi cắt ghép nên diện tích hình vuông ghép được đúng bằng diện tích hình chữ nhật ban đầu, tức là bằng $%s\\text{ cm}^2$.\n'
        '\\end{enumEX}' % (d, a, cv_hcn, d, a, s_hcn, a, a, s_hcn)
    )
    return pack_essay(noidungcauhoi, loigiai)
