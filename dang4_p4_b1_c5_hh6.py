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

def bt_dang4_p4_b1_c5_hh6(self):
    # Dạng 4: Hình sao bốn cánh ghép từ hình vuông và 4 tam giác đều trên bốn cạnh (TikZ)
    t = random.choice([25, 30, 35, 40, 45, 50, 55, 65])
    a_dec = Decimal(t) / Decimal(10)
    a_str = fmt_num(a_dec)
    cv_sao = fmt_num(Decimal(8) * a_dec)
    cv_hv = fmt_num(Decimal(4) * a_dec)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (-1.1,1.1);\n'
        '\\coordinate (B) at (1.1,1.1);\n'
        '\\coordinate (C) at (1.1,-1.1);\n'
        '\\coordinate (D) at (-1.1,-1.1);\n'
        '\\coordinate (E) at (0,3.0);\n'
        '\\coordinate (F) at (3.0,0);\n'
        '\\coordinate (G) at (0,-3.0);\n'
        '\\coordinate (H) at (-3.0,0);\n'
        '\\draw[line width=1.1pt] (A)--(E)--(B)--(F)--(C)--(G)--(D)--(H)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (A)--(B)--(C)--(D)--cycle;\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (E) circle (1pt) node[above] {$E$};\n'
        '\\fill (F) circle (1pt) node[right] {$F$};\n'
        '\\fill (G) circle (1pt) node[below] {$G$};\n'
        '\\fill (H) circle (1pt) node[left] {$H$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình vuông $ABCD$ có độ dài cạnh bằng $%s\\text{ cm}$. Trên bốn cạnh $AB, BC, CD, DA$ dựng ra phía ngoài bốn tam giác đều $ABE, BCF, CDG, DAH$ để tạo thành hình ngôi sao bốn cánh $AEBFCGDH$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hình $AEBFCGDH$ có bao nhiêu trục đối xứng? Hãy chỉ rõ các trục đối xứng đó và cho biết khi gấp theo đường thẳng $EG$ thì các đỉnh nào chồng khít lên nhau.\n'
        '\\item Tính chu vi đường viền ngoài của hình $AEBFCGDH$ theo hai cách khác nhau.\n'
        '\\item Tính tổng số đo ba góc $\\widehat{EBA} + \\widehat{ABC} + \\widehat{CBF}$ và từ đó suy ra số đo góc lõm $\\widehat{EBF}$ phía ngoài đỉnh $B$.\n'
        '\\end{enumEX}'
        % (a_str, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hình $AEBFCGDH$ giữ nguyên toàn bộ $4$ trục đối xứng của hình vuông $ABCD$, gồm:\\\\- Hai đường thẳng chứa hai đường chéo $AC$ và $BD$ của hình vuông;\\\\- Hai đường thẳng $EG$ và $FH$ (cũng chính là hai đường thẳng đi qua trung điểm các cặp cạnh đối diện của hình vuông $ABCD$).\\\\\n'
        'Khi gấp hình theo đường thẳng $EG$, nửa bên trái và nửa bên phải chồng khít lên nhau nên: đỉnh $A$ trùng với $B$, đỉnh $D$ trùng với $C$, đỉnh $H$ trùng với $F$ (còn $E$ và $G$ nằm trên trục nên giữ nguyên vị trí).\n'
        '\\item \\textbf{Cách 1:} Đường viền ngoài của hình gồm $8$ cạnh có độ dài đều bằng $%s\\text{ cm}$ ($AE, EB, BF, FC, CG, GD, DH, HA$).\\\\\n'
        'Chu vi hình $AEBFCGDH$ là: $8 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        '\\textbf{Cách 2:} Mỗi cánh tam giác đều đóng góp $2$ cạnh ngoài dài $2 \\cdot %s$ cm, có $4$ cánh bằng nhau nên chu vi là: $4 \\cdot (2 \\cdot %s) = 4 \\cdot %s = %s\\text{ (cm)}$ (tức gấp đôi chu vi hình vuông $ABCD$ là $%s\\text{ cm}$).\n'
        '\\item Trong các tam giác đều $ABE$ và $BCF$, ta có $\\widehat{EBA} = 60^\\circ$ và $\\widehat{CBF} = 60^\\circ$; trong hình vuông $ABCD$ có $\\widehat{ABC} = 90^\\circ$.\\\\\n'
        'Suy ra tổng ba góc tại đỉnh $B$ nằm bên trong hình là: $\\widehat{EBA} + \\widehat{ABC} + \\widehat{CBF} = 60^\\circ + 90^\\circ + 60^\\circ = 210^\\circ$.\\\\\n'
        'Vì tổng các góc quanh một điểm bằng $360^\\circ$ nên số đo góc $\\widehat{EBF}$ ở phía ngoài đỉnh $B$ là: $360^\\circ - 210^\\circ = 150^\\circ$.\n'
        '\\end{enumEX}'
        % (a_str, a_str, cv_sao, a_str, a_str, fmt_num(Decimal(2) * a_dec), cv_sao, cv_hv)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
