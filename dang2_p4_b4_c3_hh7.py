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

def bt_dang2_p4_b4_c3_hh7(self):
    # Dạng 2: Chứng minh định lí hai đường thẳng phân biệt cùng song song với đường thẳng thứ ba
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc = random.choice([55, 65, 75, 105, 115, 125])
        
        tikz = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (a1) at (0, 3);\n"
            "\\coordinate (a2) at (5, 3);\n"
            "\\coordinate (b1) at (0, 1.8);\n"
            "\\coordinate (b2) at (5, 1.8);\n"
            "\\coordinate (c1) at (0, 0.6);\n"
            "\\coordinate (c2) at (5, 0.6);\n"
            "\\coordinate (d1) at (1.2, 0);\n"
            "\\coordinate (d2) at (3.2, 3.6);\n"
            "\\coordinate (A) at (intersection of a1--a2 and d1--d2);\n"
            "\\coordinate (B) at (intersection of b1--b2 and d1--d2);\n"
            "\\coordinate (C) at (intersection of c1--c2 and d1--d2);\n"
            "\\draw[line width=1pt] (a1)--(a2) node[right] {$a$};\n"
            "\\draw[line width=1pt] (b1)--(b2) node[right] {$b$};\n"
            "\\draw[line width=1pt] (c1)--(c2) node[right] {$c$};\n"
            "\\draw[line width=1pt] (d1)--(d2) node[above] {$d$};\n"
            "\\fill (A) circle (1pt) node[above left] {$A$};\n"
            "\\fill (B) circle (1pt) node[above left] {$B$};\n"
            "\\fill (C) circle (1pt) node[above left] {$C$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho định lí: \\textit{"Hai đường thẳng phân biệt cùng song song với một đường thẳng thứ ba thì chúng song song với nhau"}.\\\\
            a) Phát biểu lại định lí trên dưới dạng \\textit{"Nếu ... thì ..."}, vẽ hình và viết giả thiết, kết luận bằng kí hiệu.\\\\
            b) Kẻ đường thẳng $d$ cắt $a, b, c$ lần lượt tại $A, B, C$ sao cho góc đồng vị tại $C$ có số đo bằng $%s^\\circ$. Hãy trình bày chứng minh định lí trên.%s'''
            % (goc, tikz)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Phát biểu lại: \\textit{"Nếu hai đường thẳng phân biệt cùng song song với một đường thẳng thứ ba thì chúng song song với nhau"}.\\\\
            \\begin{tabular}{|l|l|}
            \\hline
            \\textbf{GT} & $a, b, c$ là ba đường thẳng phân biệt; $a // c$ và $b // c$ \\\\
            \\hline
            \\textbf{KL} & $a // b$ \\\\
            \\hline
            \\end{tabular}
            \\item Kẻ đường thẳng $d$ cắt đường thẳng $c$ tại $C$ sao cho góc đồng vị ở vị trí chuẩn bằng $%s^\\circ$. Vì $a // c$ và $b // c$ nên $d$ cũng cắt $a$ tại $A$ và cắt $b$ tại $B$.\\\\
            - Vì $a // c$ nên cặp góc đồng vị tại $A$ và $C$ bằng nhau, do đó góc đồng vị tại $A$ bằng $%s^\\circ$.\\\\
            - Vì $b // c$ nên cặp góc đồng vị tại $B$ và $C$ bằng nhau, do đó góc đồng vị tại $B$ bằng $%s^\\circ$.\\\\
            - Từ đó suy ra cặp góc đồng vị tại $A$ và $B$ đối với hai đường thẳng $a, b$ bị cắt bởi đường thẳng $d$ bằng nhau (cùng bằng $%s^\\circ$).\\\\
            - Theo dấu hiệu nhận biết hai đường thẳng song song, suy ra $a // b$.
            \\end{enumEX}'''
            % (goc, goc, goc, goc)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

if __name__ == '__main__':
    print(bt_dang2_p4_b4_c3_hh7(None))
