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
def bt_dang16_p4_b3_c1_ds6(self):
    h_low = random.randint(142, 147)
    heights = [h_low, h_low + 3, h_low + 6, h_low + 10]
    names = ["An", "Bắc", "Cường", "Dũng"]
    # Randomize heights assignment to names
    perm = [1, 3, 0, 2]
    random.shuffle(perm)
    assigned = [(names[i], heights[perm[i]]) for i in range(4)]
    # Sort from lowest to highest
    sorted_pairs = sorted(assigned, key=lambda item: item[1])
    # Map A, B, C, D from bottom to top -> sorted_pairs[0..3]
    # Wrong claim in problem: say A is names[0], B is names[1], C is names[2], D is names[3]
    # Ensure names order is NOT already sorted
    if [x[0] for x in sorted_pairs] == names:
        assigned[0], assigned[1] = assigned[1], assigned[0]
        sorted_pairs = sorted(assigned, key=lambda item: item[1])

    desc_str = ", ".join(["bạn %s cao $%s\\text{ cm}$" % (n, h) for n, h in assigned])
    sorted_str = " < ".join(["$%s\\text{ cm}$ (%s)" % (h, n) for n, h in sorted_pairs])
    h_new = sorted_pairs[1][1] + 1
    diff_DA = sorted_pairs[3][1] - sorted_pairs[0][1]

    tikz = """\\begin{center}
\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[line width=1.5pt] (0,0)--(0,4.8);
\\draw[line width=1pt] (-0.8,0)--(0.8,0);
\\fill (0,1.1) circle (1.5pt) node[right=5pt] {$A$};
\\fill (0,2.1) circle (1.5pt) node[right=5pt] {$B$};
\\fill (0,3.2) circle (1.5pt) node[right=5pt] {$C$};
\\fill (0,4.2) circle (1.5pt) node[right=5pt] {$D$};
\\end{tikzpicture}
\\end{center}"""

    noidungcauhoi = (
        """Bốn bạn %s dựng cố định một cây sào thẳng đứng trên mặt đất rồi đánh dấu chiều cao của mỗi bạn trên cây sào bởi bốn điểm $A, B, C, D$ theo thứ tự từ dưới lên như hình vẽ. Một bạn ghi nhận thứ tự bốn điểm $A, B, C, D$ lần lượt ứng với chiều cao của bốn bạn %s. Biết %s. %s
\\begin{enumEX}[a)]{1}
\\item Theo em, bạn đó ghi như vậy có đúng không? Nếu chưa đúng thì phải sửa tên ứng với mỗi điểm $A, B, C, D$ như thế nào?
\\item Tính khoảng cách giữa điểm $D$ và điểm $A$ trên cây sào. Nếu có thêm bạn Minh cao $%s\\text{ cm}$ đánh dấu lên cây sào đó thì điểm đánh dấu của Minh nằm giữa hai điểm nào?
\\end{enumEX}"""
        % (", ".join(names), ", ".join(names), desc_str, tikz, str(h_new))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Sắp xếp chiều cao của bốn bạn theo thứ tự từ thấp đến cao ta được:\\
%s.\\
Vì các điểm được đánh dấu từ dưới lên theo thứ tự $A, B, C, D$ nên chiều cao tăng dần từ $A$ đến $D$. Do thứ tự chiều cao thực tế không khớp với thứ tự %s nên bạn đó ghi chưa đúng.\\
Sửa lại cho đúng: điểm $A$ ứng với bạn %s ($%s\\text{ cm}$), điểm $B$ ứng với bạn %s ($%s\\text{ cm}$), điểm $C$ ứng với bạn %s ($%s\\text{ cm}$), điểm $D$ ứng với bạn %s ($%s\\text{ cm}$).
\\item Khoảng cách giữa điểm cao nhất $D$ và điểm thấp nhất $A$ trên cây sào là:\\
$%s - %s = %s\\text{ (cm)}$.\\
Vì $%s < %s < %s$ nên điểm đánh dấu chiều cao của bạn Minh ($%s\\text{ cm}$) nằm giữa hai điểm $B$ ($%s\\text{ cm}$) và $C$ ($%s\\text{ cm}$).
\\end{enumEX}"""
        % (
            sorted_str,
            ", ".join(names),
            sorted_pairs[0][0], str(sorted_pairs[0][1]),
            sorted_pairs[1][0], str(sorted_pairs[1][1]),
            sorted_pairs[2][0], str(sorted_pairs[2][1]),
            sorted_pairs[3][0], str(sorted_pairs[3][1]),
            str(sorted_pairs[3][1]), str(sorted_pairs[0][1]), str(diff_DA),
            str(sorted_pairs[1][1]), str(h_new), str(sorted_pairs[2][1]),
            str(h_new), str(sorted_pairs[1][1]), str(sorted_pairs[2][1]),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
