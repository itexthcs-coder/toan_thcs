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

def bt_dang19_p4_b2_c6_ds6(self):
    # Dạng 19: So sánh đơn giá hai hộp bút để chọn hộp rẻ hơn và tính số tiền tiết kiệm (TikZ)
    cfgs = [
        ((12, 75), (15, 88), 60),
        ((10, 64), (12, 75), 60),
        ((8, 50), (12, 73), 24),
        ((9, 55), (12, 76), 36),
        ((10, 58), (15, 85), 30)
    ]
    (n1, p1), (n2, p2), M_pens = random.choice(cfgs)
    f1 = Fraction(p1, n1)
    f2 = Fraction(p2, n2)
    mc = math.lcm(n1, n2)
    m1 = p1 * (mc // n1)
    m2 = p2 * (mc // n2)
    sym = '>' if f1 > f2 else '<'
    cheaper_box = 'Hộp II (%s chiếc)' % n2 if f2 < f1 else 'Hộp I (%s chiếc)' % n1
    save_amt = abs(m1 - m2)

    q1, r1 = f1.numerator // f1.denominator, f1.numerator % f1.denominator
    q2, r2 = f2.numerator // f2.denominator, f2.numerator % f2.denominator

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.88, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\draw[line width=1pt] (0,0) rectangle (3.8,1.5);\n'
        '\\node at (1.9,1.0) {\\textbf{Hộp I}: $%s$ chiếc bút};\n'
        '\\node at (1.9,0.45) {Giá: $%s$ nghìn đồng};\n'
        '\\draw[line width=1pt] (4.8,0) rectangle (8.6,1.5);\n'
        '\\node at (6.7,1.0) {\\textbf{Hộp II}: $%s$ chiếc bút};\n'
        '\\node at (6.7,0.45) {Giá: $%s$ nghìn đồng};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (n1, p1, n2, p2)
    )

    noidungcauhoi = ('''Một cửa hàng văn phòng phẩm bán cùng một loại bút bi theo hai quy cách đóng hộp như hình vẽ:
%s
\\begin{enumEX}[a)]{1}
\\item Viết phân số biểu thị giá tiền (nghìn đồng) của mỗi chiếc bút trong từng hộp, rồi rút gọn về phân số tối giản và đổi sang hỗn số dương.
\\item Quy đồng mẫu số để cho biết nên mua loại hộp nào thì giá mỗi chiếc bút rẻ hơn. Nếu mua đúng $%s$ chiếc bút theo phương án rẻ hơn thay vì phương án còn lại thì tiết kiệm được bao nhiêu nghìn đồng?
\\end{enumEX}''' % (tikz, M_pens))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Giá tiền mỗi chiếc bút ở Hộp I là: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}$ (nghìn đồng).\\\\
Giá tiền mỗi chiếc bút ở Hộp II là: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}$ (nghìn đồng).
\\item Quy đồng hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ về mẫu chung $\\text{BCNN}(%s, %s) = %s$:\\\\
$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Vì $%s %s %s$ nên $\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$.\\\\
Do đó mua %s thì giá tính trên mỗi chiếc bút rẻ hơn.\\\\
Khi mua $%s$ chiếc bút:\\\\
- Theo Hộp I cần mua $%s : %s = %s$ hộp, hết $%s \\cdot %s = %s$ (nghìn đồng).\\\\
- Theo Hộp II cần mua $%s : %s = %s$ hộp, hết $%s \\cdot %s = %s$ (nghìn đồng).\\\\
Vậy số tiền tiết kiệm được khi chọn cách rẻ hơn là: $|%s - %s| = %s$ (nghìn đồng).
\\end{enumEX}''' % (
        p1, n1, f1.numerator, f1.denominator, q1, r1, f1.denominator,
        p2, n2, f2.numerator, f2.denominator, q2, r2, f2.denominator,
        p1, n1, p2, n2, n1, n2, mc,
        p1, n1, m1, mc, p2, n2, m2, mc,
        m1, sym, m2, p1, n1, sym, p2, n2, cheaper_box,
        M_pens,
        M_pens, n1, M_pens // n1, M_pens // n1, p1, m1,
        M_pens, n2, M_pens // n2, M_pens // n2, p2, m2,
        m1, m2, save_amt
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
