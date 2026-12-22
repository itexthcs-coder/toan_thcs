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

def bt_dang14_p4_b3_c4_hh6(self):
    w = randint(3, 8)
    h = randint(2, 6)
    cv = 6 * (w + h)
    s_thang = 6 * w * h

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(3.6,0)--(3.6,0.8)--(2.4,0.8)--(2.4,1.6)--(1.2,1.6)--(1.2,2.4)--(0,2.4)--cycle;\n'
        '\\node[left] at (0,1.2) {$%s\\text{ cm}$};\n'
        '\\node[below] at (1.8,0) {$%s\\text{ cm}$};\n'
        '\\node[above] at (0.6,2.4) {$%s\\text{ cm}$};\n'
        '\\node[right] at (3.6,0.4) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (3 * h, 3 * w, w, h)
    )

    noidungcauhoi = (
        'Cho một đa giác dạng bậc thang gồm $3$ bậc đều nhau (mỗi bậc rộng $%s\\text{ cm}$, cao $%s\\text{ cm}$), có chiều cao toàn phần $%s\\text{ cm}$ và đáy rộng $%s\\text{ cm}$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính chu vi của đa giác bậc thang đó.\n'
        '\\item Tính diện tích của đa giác bằng cách chia thành $3$ cột đứng (hoặc ghép với một đa giác bậc thang giống hệt nó để thành một hình chữ nhật lớn).\n'
        '\\end{enumEX}' % (w, h, 3 * h, 3 * w, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tổng độ dài $3$ đoạn nằm ngang phía trên bằng độ dài cạnh đáy dưới là $%s\\text{ cm}$; tổng độ dài $3$ đoạn thẳng đứng phía phải bằng chiều cao cạnh trái là $%s\\text{ cm}$.\\\\\n'
        'Vậy chu vi đa giác bậc thang là: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\n'
        '\\item Chia đa giác thành $3$ hình chữ nhật đứng từ trái sang phải có cùng chiều rộng $%s\\text{ cm}$ và chiều cao lần lượt là $%s\\text{ cm}, %s\\text{ cm}, %s\\text{ cm}$:\\\\\n'
        '- Cột 1: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '- Cột 2: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '- Cột 3: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Tổng diện tích đa giác bậc thang là: $%s + %s + %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '(Nhận xét: Ghép hai đa giác bậc thang như vậy với nhau sẽ tạo thành một hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ có diện tích $%s\\text{ cm}^2$, lấy một nửa cũng được $%s\\text{ cm}^2$.)\n'
        '\\end{enumEX}'
        % (3 * w, 3 * h, 3 * w, 3 * h, cv, w, 3 * h, 2 * h, h,
           w, 3 * h, 3 * w * h, w, 2 * h, 2 * w * h, w, h, w * h,
           3 * w * h, 2 * w * h, w * h, s_thang, 3 * w, 4 * h, 12 * w * h, s_thang)
    )
    return pack_essay(noidungcauhoi, loigiai)
