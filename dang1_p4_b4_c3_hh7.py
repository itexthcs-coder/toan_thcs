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

def bt_dang1_p4_b4_c3_hh7(self):
    # Dạng 1: Chứng minh hai tia phân giác của hai góc đồng vị bằng nhau thì song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc = random.choice([50, 60, 70, 80, 100, 110, 120])
        nua_goc = goc // 2
        
        tikz = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (1.5, 2.5);\n"
            "\\coordinate (B) at (0.5, 0.5);\n"
            "\\coordinate (a1) at (-1, 2.5);\n"
            "\\coordinate (a2) at (5, 2.5);\n"
            "\\coordinate (b1) at (-1, 0.5);\n"
            "\\coordinate (b2) at (5, 0.5);\n"
            "\\coordinate (c1) at (0, -0.5);\n"
            "\\coordinate (c2) at (2.25, 4);\n"
            "\\coordinate (x) at (4.5, 3.8);\n"
            "\\coordinate (y) at (3.5, 1.8);\n"
            "\\draw[line width=1pt] (a1)--(a2) node[right] {$a$};\n"
            "\\draw[line width=1pt] (b1)--(b2) node[right] {$b$};\n"
            "\\draw[line width=1pt] (c1)--(c2) node[above] {$c$};\n"
            "\\draw[line width=1pt] (A)--(x) node[right] {$x$};\n"
            "\\draw[line width=1pt] (B)--(y) node[right] {$y$};\n"
            "\\fill (A) circle (1pt) node[above left] {$A$};\n"
            "\\fill (B) circle (1pt) node[above left] {$B$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho đường thẳng $c$ cắt hai đường thẳng song song $a$ và $b$ lần lượt tại $A$ và $B$ sao cho cặp góc đồng vị $\\widehat{cAa} = \\widehat{cBb} = %s^\\circ$ (như hình vẽ). Vẽ tia $Ax$ và tia $By$ lần lượt là tia phân giác của $\\widehat{cAa}$ và $\\widehat{cBb}$.\\\\
            a) Viết giả thiết và kết luận của bài toán bằng kí hiệu.\\\\
            b) Tính số đo $\\widehat{cAx}$ và chứng minh rằng $Ax // By$.%s'''
            % (goc, tikz)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Giả thiết và kết luận của bài toán được tóm tắt trong bảng sau:\\\\
            \\begin{tabular}{|l|l|}
            \\hline
            \\textbf{GT} & $a // b$, $c \\cap a = \\{A\\}$, $c \\cap b = \\{B\\}$, $\\widehat{cAa} = \\widehat{cBb} = %s^\\circ$; $Ax, By$ lần lượt là tia phân giác của $\\widehat{cAa}, \\widehat{cBb}$ \\\\
            \\hline
            \\textbf{KL} & Tính $\\widehat{cAx}$ và chứng minh $Ax // By$ \\\\
            \\hline
            \\end{tabular}
            \\item Vì $Ax$ là tia phân giác của $\\widehat{cAa}$ nên:\\\\
            $\\widehat{cAx} = \\dfrac{1}{2}\\widehat{cAa} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.\\\\
            Vì $By$ là tia phân giác của $\\widehat{cBb}$ nên:\\\\
            $\\widehat{cBy} = \\dfrac{1}{2}\\widehat{cBb} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.\\\\
            Suy ra $\\widehat{cAx} = \\widehat{cBy}$ (cùng bằng $%s^\\circ$).\\\\
            Mà $\\widehat{cAx}$ và $\\widehat{cBy}$ nằm ở vị trí đồng vị đối với hai đường thẳng $Ax, By$ bị cắt bởi đường thẳng $c$.\\\\
            Theo dấu hiệu nhận biết hai đường thẳng song song, suy ra $Ax // By$.
            \\end{enumEX}'''
            % (goc, goc, nua_goc, goc, nua_goc, nua_goc)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

if __name__ == '__main__':
    print(bt_dang1_p4_b4_c3_hh7(None))
