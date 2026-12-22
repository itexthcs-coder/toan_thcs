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

def bt_dang14_p4_b1_c4_hh6(self):
    a = random.randint(2, 7)
    n_lon = random.randint(15, 35)
    cv_lon = (n_lon + 2) * a
    k_max = random.randint(12, 25)
    L_du = random.randint(1, a - 1) if a > 2 else 1
    L = (k_max + 2) * a + L_du

    noidungcauhoi = (
        'Xét dãy hình được tạo thành bằng cách ghép $n$ hình tam giác đều giống nhau có cạnh bằng $%s\\text{ cm}$ liên tiếp nhau dọc theo các cạnh chung thành một dải thẳng hàng (khi $n = 1$ có $1$ tam giác đều; khi $n = 2$ có $2$ tam giác đều ghép thành hình thoi; khi $n = 3$ thành hình thang cân; ...).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lập bảng tính chu vi của hình ghép khi $n = 1, 2, 3, 4$.\n'
        '\\item Rút ra quy luật tính chu vi theo $n$ và áp dụng tính chu vi của hình ghép khi $n = %s$.\n'
        '\\item Với một sợi dây đồng dài $%s\\text{ cm}$, người ta có thể uốn thành đường viền của hình ghép gồm nhiều nhất bao nhiêu tam giác đều cạnh $%s\\text{ cm}$ theo quy luật trên?\n'
        '\\end{enumEX}' % (a, n_lon, L, a)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi ghép thêm $1$ tam giác đều vào dải, ta mất $1$ cạnh chung ở bên trong nhưng thêm $2$ cạnh mới ở bên ngoài, nên đường viền tăng thêm đúng $1$ cạnh ($%s\\text{ cm}$). Ta có bảng sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|c|c|c|}\n'
        '\\hline\n'
        'Số tam giác đều ($n$) & $1$ & $2$ & $3$ & $4$ \\\\\n'
        '\\hline\n'
        'Số cạnh trên đường viền & $3$ & $4$ & $5$ & $6$ \\\\\n'
        '\\hline\n'
        'Chu vi hình ghép (cm) & $%s$ & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Quy luật: Hình ghép từ $n$ tam giác đều có $n + 2$ cạnh trên đường viền ngoài, do đó chu vi là $(n + 2) \\cdot %s\\text{ (cm)}$.\\\\\n'
        'Với $n = %s$, chu vi hình ghép là: $(%s + 2) \\cdot %s = %s \\cdot %s = %s\\text{ (cm)}$.\n'
        '\\item Thực hiện phép chia độ dài dây cho độ dài một cạnh:\\\\\n'
        '$%s = %s \\cdot %s + %s$, nên sợi dây uốn được nhiều nhất $%s$ cạnh dài $%s\\text{ cm}$ (dư $%s\\text{ cm}$).\\\\\n'
        'Số tam giác đều ghép được nhiều nhất là: $n = %s - 2 = %s$ (tam giác đều).\n'
        '\\end{enumEX}' % (
            a, 3 * a, 4 * a, 5 * a, 6 * a,
            a, n_lon, n_lon, a, n_lon + 2, a, cv_lon,
            L, a, k_max + 2, L_du, k_max + 2, a, L_du, k_max + 2, k_max
        )
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
