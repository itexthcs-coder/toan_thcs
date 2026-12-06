# -*- coding: utf-8 -*-
"""
Created on Sun Dec 06 15:33:00 2026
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
from fractions import Fraction as frac
from random import randint, choice, shuffle
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP

def bt_dang15_p4_b4_c3_hh7(self):
    # Dạng 15: Hai góc có cạnh tương ứng vuông góc / đường gấp khúc vuông góc
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_O = random.choice([30, 35, 40, 45, 50, 55])
        goc_OBA = 90 - goc_O
        
        tikz = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0, 0);\n"
            "\\coordinate (x) at (5.5, 0);\n"
            "\\coordinate (y) at (4.5, 3.2);\n"
            "\\coordinate (A) at (1.8, 0);\n"
            "\\coordinate (B) at (1.8, 1.28);\n"
            "\\coordinate (C) at (2.71, 0);\n"
            "\\coordinate (D) at (2.71, 1.93);\n"
            "\\draw[line width=1pt] (O)--(x) node[right] {$x$};\n"
            "\\draw[line width=1pt] (O)--(y) node[above] {$y$};\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--(D);\n"
            "\\fill (O) circle (1pt) node[below left] {$O$};\n"
            "\\fill (A) circle (1pt) node[below] {$A$};\n"
            "\\fill (B) circle (1pt) node[above left] {$B$};\n"
            "\\fill (C) circle (1pt) node[below] {$C$};\n"
            "\\fill (D) circle (1pt) node[above left] {$D$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho góc nhọn $\\widehat{xOy} = %s^\\circ$. Lấy điểm $A$ trên tia $Ox$ ($A \\neq O$). Từ $A$ kẻ đường thẳng vuông góc với $Ox$ cắt tia $Oy$ tại $B$. Từ $B$ kẻ đường thẳng vuông góc với $Oy$ cắt tia $Ox$ tại $C$. Từ $C$ kẻ đường thẳng vuông góc với $Ox$ cắt tia $Oy$ tại $D$ (như hình vẽ).\\\\
            a) Chứng minh rằng $AB // CD$.\\\\
            b) Tính số đo $\\widehat{OBA}$ và $\\widehat{BCD}$.%s'''
            % (goc_O, tikz)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Theo cách dựng hình, ta có:\\\\
            - Đường thẳng $AB$ vuông góc với tia $Ox$ tại $A$ nên $AB \\perp Ox$.\\\\
            - Đường thẳng $CD$ vuông góc với tia $Ox$ tại $C$ nên $CD \\perp Ox$.\\\\
            Vì hai đường thẳng phân biệt $AB$ và $CD$ cùng vuông góc với đường thẳng $Ox$ nên theo định lí về quan hệ giữa tính vuông góc và tính song song, suy ra $AB // CD$.
            \\item Xét tam giác $OAB$ vuông tại $A$ (vì $\\widehat{OAB} = 90^\\circ$), ta có:\\\\
            $\\widehat{OBA} = 90^\\circ - \\widehat{xOy} = 90^\\circ - %s^\\circ = %s^\\circ$.\\\\
            Mặt khác, theo cách dựng thì $BC \\perp Oy$ tại $B$ nên $\\widehat{OBC} = 90^\\circ$.\\\\
            Tia $BA$ nằm trong góc $\\widehat{OBC}$ nên $\\widehat{ABC} = \\widehat{OBC} - \\widehat{OBA} = 90^\\circ - %s^\\circ = %s^\\circ$.\\\\
            Vì $AB // CD$ nên hai góc so le trong bằng nhau: $\\widehat{BCD} = \\widehat{ABC} = %s^\\circ$.
            \\end{enumEX}'''
            % (goc_O, goc_OBA, goc_OBA, goc_O, goc_O)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

if __name__ == '__main__':
    print(bt_dang15_p4_b4_c3_hh7(None))
