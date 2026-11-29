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
        s = f"{val:.6f}".rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return f"\\dfrac{{{val.numerator}}}{{{val.denominator}}}"
    return str(val)

def bt_dang16_p4_b2_c9_hh8(self):
    # Dạng 16: Bài toán thực tế - Đo chiều cao tháp qua gương phẳng (g.g)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        cd_list = [Decimal('1.2'), Decimal('1.5'), Decimal('1.6')]
        cd = random.choice(cd_list)
        ed = Decimal('1.6')
        k = randint(15, 30)
        bc = cd * k
        ab = ed * k

        tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (B) at (0,0);
\\coordinate (A) at (0,3.6);
\\coordinate (C) at (4.2,0);
\\coordinate (D) at (5.6,0);
\\coordinate (E) at (5.6,1.2);
\\draw[line width=1pt] (B)--(D) (A)--(B) (E)--(D) (A)--(C) (C)--(E);
\\fill (A) circle (1pt) node[above] {$A$};
\\fill (B) circle (1pt) node[below] {$B$};
\\fill (C) circle (1pt) node[below] {$C$};
\\fill (D) circle (1pt) node[below] {$D$};
\\fill (E) circle (1pt) node[above] {$E$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Để đo chiều cao của một tháp truyền hình $AB$ mà không thể trèo lên đỉnh, một nhóm học sinh đặt một chiếc gương phẳng nằm ngửa trên mặt đất tại điểm $C$ cách chân tháp $B$ một khoảng $BC = %s\\text{ m}$. Một bạn học sinh có mắt tại $E$ cao $ED = %s\\text{ m}$ so với mặt đất đứng lùi ra xa gương theo phương thẳng hàng với chân tháp đến vị trí $D$ cách gương $CD = %s\\text{ m}$ thì nhìn thấy ảnh đỉnh tháp $A$ nằm đúng tâm gương (biết theo định luật phản xạ ánh sáng, góc tới bằng góc phản xạ nên $\\widehat{ACB} = \\widehat{ECD}$). %s
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta ABC \\sim \\Delta EDC$.
\\item Tính chiều cao $AB$ của tháp truyền hình.
\\end{enumEX}""" % (fmt_num(bc), fmt_num(ed), fmt_num(cd), tikz))

        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Vì tháp truyền hình và người đứng thẳng vuông góc với mặt đất nên $\\widehat{ABC} = \\widehat{EDC} = 90^\\circ$.\\
Xét $\\Delta ABC$ và $\\Delta EDC$, ta có:\\
$\\widehat{ABC} = \\widehat{EDC} = 90^\\circ$;\\
$\\widehat{ACB} = \\widehat{ECD}$ (theo định luật phản xạ ánh sáng).\\
Vậy $\\Delta ABC \\sim \\Delta EDC$ (g.g).
\\item Vì $\\Delta ABC \\sim \\Delta EDC$ (chứng minh trên) nên $\\dfrac{AB}{ED} = \\dfrac{BC}{CD}$.\\
Thay số: $\\dfrac{AB}{%s} = \\dfrac{%s}{%s} \\Rightarrow AB = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (m)}$.\\
Vậy chiều cao của tháp truyền hình là $%s\\text{ m}$.
\\end{enumEX}""" % (fmt_num(ed), fmt_num(bc), fmt_num(cd), fmt_num(ed), fmt_num(bc), fmt_num(cd), fmt_num(ab), fmt_num(ab)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    print(content)
    return content
