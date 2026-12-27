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

def bt_dang12_p4_b1_c6_ds6(self):
    # Dạng 12: Biểu diễn phần tô màu trên hình chữ nhật chia phần và bài toán thay đổi số ô (TikZ)
    cfgs = [
        (3, 4, [(0, 2), (1, 2), (2, 2), (0, 1)], 2, 3, 3, 4),   # 12 o, san 4 -> muc tieu 2/3 (8 o, them 4) va 3/4 (9 o, them 5)
        (3, 5, [(0, 2), (1, 2), (2, 2)], 2, 5, 3, 5),           # 15 o, san 3 -> muc tieu 2/5 (6 o, them 3) va 3/5 (9 o, them 6)
        (4, 5, [(0, 3), (1, 3), (2, 3), (3, 3)], 1, 2, 3, 4)    # 20 o, san 4 -> muc tieu 1/2 (10 o, them 6) va 3/4 (15 o, them 11)
    ]
    rows, cols, shaded, p1, q1, p2, q2 = random.choice(cfgs)
    tot = rows * cols
    cur = len(shaded)
    f_sh = Fraction(cur, tot)
    f_un = Fraction(tot - cur, tot)
    need1 = (tot * p1) // q1
    add1 = need1 - cur
    need2 = (tot * p2) // q2
    add2 = need2 - cur

    sh_cmds = '\n'.join(['\\fill[black!28] (%s,%s) rectangle (%s,%s);' % (x, y, x + 1, y + 1) for x, y in shaded])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.62, font=\\footnotesize, line join=round, line cap=round]\n'
        '%s\n'
        '\\draw[step=1cm, line width=1pt] (0,0) grid (%s,%s);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (sh_cmds, cols, rows)
    )

    noidungcauhoi = (
        'Cho hình chữ nhật được chia thành $%s$ ô vuông nhỏ bằng nhau và đã tô màu $%s$ ô vuông (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Viết các phân số tối giản biểu thị phần đã tô màu và phần không tô màu so với toàn bộ hình chữ nhật.\n'
        '\\item Để phần tô màu biểu thị phân số $\\dfrac{%s}{%s}$ thì cần tô thêm bao nhiêu ô vuông? Nếu muốn biểu thị phân số $\\dfrac{%s}{%s}$ thì cần tất cả bao nhiêu ô tô màu?\n'
        '\\end{enumEX}'
        % (tot, cur, tikz, p1, q1, p2, q2)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hình chữ nhật có $%s \\cdot %s = %s$ ô vuông bằng nhau, trong đó có $%s$ ô tô màu và $%s - %s = %s$ ô không tô màu.\\\\\n'
        '- Phân số biểu thị phần đã tô màu là $\\dfrac{%s}{%s}$, rút gọn tối giản bằng $\\dfrac{%s}{%s}$.\\\\\n'
        '- Phân số biểu thị phần không tô màu là $\\dfrac{%s}{%s}$, rút gọn tối giản bằng $\\dfrac{%s}{%s}$.\n'
        '\\item Quy đồng về mẫu số $%s$:\\\\\n'
        '- Ta có $\\dfrac{%s}{%s} = \\dfrac{%s \\cdot %s}{%s \\cdot %s} = \\dfrac{%s}{%s}$. Vậy cần có $%s$ ô tô màu, tức phải tô thêm $%s - %s = %s$ (ô vuông).\\\\\n'
        '- Tương tự $\\dfrac{%s}{%s} = \\dfrac{%s \\cdot %s}{%s \\cdot %s} = \\dfrac{%s}{%s}$. Vậy cần tất cả $%s$ ô tô màu (cần tô thêm $%s - %s = %s$ ô).\n'
        '\\end{enumEX}'
        % (rows, cols, tot, cur, tot, cur, tot - cur, cur, tot, f_sh.numerator, f_sh.denominator, tot - cur, tot, f_un.numerator, f_un.denominator, tot, p1, q1, p1, tot // q1, q1, tot // q1, need1, tot, need1, need1, cur, add1, p2, q2, p2, tot // q2, q2, tot // q2, need2, tot, need2, need2, cur, add2)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
