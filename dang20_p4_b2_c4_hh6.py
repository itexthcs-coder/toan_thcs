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

def bt_dang20_p4_b2_c4_hh6(self):
    k = random.choice([6, 8, 10, 12])
    a_dm = random.choice([25, 30, 35])
    a_dec = Decimal(str(a_dm)) / Decimal('10')
    b_dm = random.choice([45, 50, 55])
    b_dec = Decimal(str(b_dm)) / Decimal('10')
    a_str = fmt_num(a_dec)
    b_str = fmt_num(b_dec)

    le_duong = (Decimal(str(k)) * a_dec).normalize()
    le_str = fmt_num(le_duong)
    tong_son = (Decimal('2') * le_duong + Decimal(str(k + 1)) * b_dec).normalize()
    tong_son_str = fmt_num(tong_son)
    gia = random.choice([40, 50, 60])
    tien_dec = (tong_son * Decimal(str(gia))).normalize()
    tien_str = fmt_num(tien_dec)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(6,0)--(7,1.8)--(1,1.8)--cycle;\n'
        '\\draw[line width=1pt] (1.5,0)--(2.5,1.8) (3.0,0)--(4.0,1.8) (4.5,0)--(5.5,1.8);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Dọc theo một đoạn lề đường thẳng, người ta kẻ vạch sơn chia thành $%s$ ô đỗ xe có dạng hình bình hành giống nhau nằm liền kề nhau (hình minh họa $4$ ô đầu tiên bên dưới). Mỗi ô đỗ xe có cạnh song song với lề đường dài $%s\\text{ m}$ và vạch kẻ cạnh xiên dài $%s\\text{ m}$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính tổng chiều dài đoạn lề đường dành cho cả $%s$ ô đỗ xe trên.\n'
        '\\item Tính tổng chiều dài vạch sơn cần kẻ cho toàn bộ $%s$ ô đỗ xe (bao gồm hai đường biên trên, dưới song song với lề đường và tất cả các vạch kẻ cạnh xiên ngăn cách giữa các ô).\n'
        '\\item Biết chi phí sơn mỗi mét vạch kẻ là $%s\\,000$ đồng. Tính tổng chi phí sơn toàn bộ bãi đỗ xe đó.\n'
        '\\end{enumEX}' % (k, a_str, b_str, tikz, k, k, gia)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì có $%s$ ô đỗ xe đặt liền kề dọc lề đường nên tổng chiều dài đoạn lề đường là:\\\\\n'
        '$%s \\cdot %s = %s\\text{ (m)}$.\n'
        '\\item Đếm số vạch sơn cần kẻ cho $%s$ ô đỗ xe:\\\\\n'
        '- Có $2$ đường biên dài song song với lề đường, mỗi đường dài $%s\\text{ m}$, tổng độ dài là $2 \\cdot %s = %s\\text{ (m)}$.\\\\\n'
        '- Giữa $%s$ ô đỗ xe và hai đầu ngoài có tất cả $%s + 1 = %s$ vạch kẻ cạnh xiên, mỗi vạch dài $%s\\text{ m}$, tổng độ dài là $%s \\cdot %s = %s\\text{ (m)}$.\\\\\n'
        'Tổng chiều dài vạch sơn cần kẻ là: $%s + %s = %s\\text{ (m)}$.\n'
        '\\item Tổng chi phí sơn toàn bộ bãi đỗ xe là: $%s \\cdot %s\\,000 = %s\\,000$ (đồng).\n'
        '\\end{enumEX}' % (
            k, k, a_str, le_str,
            k, le_str, le_str, fmt_num(Decimal('2') * le_duong),
            k, k, k + 1, b_str, k + 1, b_str, fmt_num(Decimal(str(k + 1)) * b_dec),
            fmt_num(Decimal('2') * le_duong), fmt_num(Decimal(str(k + 1)) * b_dec), tong_son_str,
            tong_son_str, gia, tien_str
        )
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
