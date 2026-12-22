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

def bt_dang10_p4_b1_c4_hh6(self):
    a = random.randint(10, 24)
    b = random.randint(2, (a - 2) // 2)
    cv = 4 * a
    dt_con = a * a - 2 * b * b
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(2.2,0)--(2.2,0.6)--(2.8,0.6)--(2.8,2.8)--(0.6,2.8)--(0.6,2.2)--(0,2.2)--cycle;\n'
        '\\draw[line width=1pt, dashed] (0,2.2)--(0,2.8)--(0.6,2.8) (2.2,0)--(2.8,0)--(2.8,0.6);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Từ một hình vuông ban đầu cạnh $a$ (cm), người ta cắt bỏ ở hai góc đối diện hai hình vuông nhỏ giống nhau có cạnh bằng $b$ (cm) với $2b < a$ (phần nét đứt như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy giải thích vì sao chu vi của phần hình còn lại (viền nét liền) luôn bằng $4 \\cdot a$ và không phụ thuộc vào độ dài $b$.\n'
        '\\item Biết $a = %s\\text{ cm}$ và $b = %s\\text{ cm}$. Hãy tính chu vi và diện tích của phần hình còn lại.\n'
        '\\end{enumEX}' % (tikz, a, b)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Ở mỗi góc bị cắt đi một hình vuông nhỏ cạnh $b$: ta bị mất hai đoạn nét đứt có độ dài lần lượt bằng $b$ và $b$, đồng thời xuất hiện thêm hai cạnh nét liền bên trong góc khuyết cũng có độ dài bằng $b$ và $b$.\\\\\n'
        'Do đó tổng độ dài các cạnh dọc và cạnh ngang trên đường viền không thay đổi ở cả hai góc.\\\\\n'
        'Vậy chu vi của phần hình còn lại luôn bằng chu vi hình vuông ban đầu là $4 \\cdot a\\text{ (cm)}$, hoàn toàn không phụ thuộc vào $b$.\n'
        '\\item Với $a = %s\\text{ cm}$ và $b = %s\\text{ cm}$:\\\\\n'
        '- Chu vi phần hình còn lại là: $4 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        '- Diện tích hình vuông ban đầu là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '- Tổng diện tích hai hình vuông nhỏ bị cắt bỏ là: $2 \\cdot (%s \\cdot %s) = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '- Diện tích phần hình còn lại là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}' % (a, b, a, cv, a, a, a * a, b, b, 2 * b * b, a * a, 2 * b * b, dt_con)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
