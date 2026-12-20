# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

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
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

ROMAN_30 = {
    1: 'I', 2: 'II', 3: 'III', 4: 'IV', 5: 'V',
    6: 'VI', 7: 'VII', 8: 'VIII', 9: 'IX', 10: 'X',
    11: 'XI', 12: 'XII', 13: 'XIII', 14: 'XIV', 15: 'XV',
    16: 'XVI', 17: 'XVII', 18: 'XVIII', 19: 'XIX', 20: 'XX',
    21: 'XXI', 22: 'XXII', 23: 'XXIII', 24: 'XXIV', 25: 'XXV',
    26: 'XXVI', 27: 'XXVII', 28: 'XXVIII', 29: 'XXIX', 30: 'XXX',
}

def bt_dang18_p4_b2_c1_ds6(self):
    # Đồng hồ chỉ h giờ đúng -> sau k giờ đồng hồ chỉ mấy giờ (viết La Mã), và bài toán chia mặt đồng hồ thành 2 nửa có tổng bằng nhau (39)!
    h_start = random.choice([3, 4, 8, 9])
    k = random.choice([2, 3])
    h_end = h_start + k
    if h_end > 12:
        h_end -= 12
    hand_coords = {3: '1.1,0', 4: '0.95,-0.55', 8: '-0.95,-0.55', 9: '-1.1,0'}

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) circle (2.2);\n'
        '\\node at (90:1.75) {XII};\n'
        '\\node at (60:1.75) {I};\n'
        '\\node at (30:1.75) {II};\n'
        '\\node at (0:1.75) {III};\n'
        '\\node at (-30:1.75) {IV};\n'
        '\\node at (-60:1.75) {V};\n'
        '\\node at (-90:1.75) {VI};\n'
        '\\node at (-120:1.75) {VII};\n'
        '\\node at (-150:1.75) {VIII};\n'
        '\\node at (180:1.75) {IX};\n'
        '\\node at (150:1.75) {X};\n'
        '\\node at (120:1.75) {XI};\n'
        '\\draw[line width=1.2pt, ->] (0,0)--(0,1.4);\n'
        '\\draw[line width=1.6pt, ->] (0,0)--(%s);\n'
        '\\fill (0,0) circle (1.5pt);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % hand_coords[h_start]
    )

    noidungcauhoi = (
        """Quan sát mặt đồng hồ cổ điển ghi số La Mã từ $\\text{I}$ đến $\\text{XII}$ như hình vẽ dưới đây:
%s
\\begin{enumEX}[a)]{1}
\\item Cho biết hiện tại đồng hồ đang chỉ mấy giờ đúng? Sau $%s$ giờ nữa, kim giờ sẽ chỉ vào chữ số La Mã nào?
\\item Tính tổng giá trị thập phân của tất cả $12$ số trên mặt đồng hồ. Từ đó, hãy chỉ ra một cách kẻ một đường thẳng cắt mặt đồng hồ thành hai phần sao cho tổng các số ở mỗi phần bằng nhau.
\\end{enumEX}"""
        % (tikz, str(k))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Kim phút chỉ vào số $\\text{XII}$ ($12$) và kim giờ chỉ vào số $\\text{%s}$ ($%s$) nên hiện tại đồng hồ đang chỉ đúng $%s$ giờ.\\\\
Sau $%s$ giờ nữa, kim giờ chỉ vào số $%s + %s = %s$ giờ, viết bằng số La Mã là $\\text{%s}$.
\\item Tổng giá trị thập phân của tất cả $12$ số trên mặt đồng hồ là:\\\\
$1 + 2 + 3 + \\dots + 12 = \\dfrac{(1 + 12) \\cdot 12}{2} = 78$.\\\\
Để hai phần có tổng bằng nhau thì mỗi phần phải có tổng bằng $78 : 2 = 39$.\\\\
Nhận xét: $10 + 11 + 12 + 1 + 2 + 3 = 39$ và $4 + 5 + 6 + 7 + 8 + 9 = 39$.\\\\
Do đó, chỉ cần kẻ một đường thẳng đi qua giữa hai số $\\text{IX}, \\text{X}$ và giữa hai số $\\text{III}, \\text{IV}$, ta sẽ chia mặt đồng hồ thành hai phần có tổng các số đều bằng $39$.
\\end{enumEX}"""
        % (ROMAN_30[h_start], str(h_start), str(h_start),
           str(k), str(h_start), str(k), str(h_end), ROMAN_30[h_end])
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
