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

def bt_dang9_p4_b4_c3_hh7(self):
    # Dạng 9: Hai tia phân giác của hai góc trong cùng phía vuông góc thì hai đường thẳng song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_mAB = random.choice([25, 30, 35, 40, 45, 50, 55])
        goc_nBA = 90 - goc_mAB
        goc_A1 = 2 * goc_mAB
        goc_B1 = 2 * goc_nBA
        
        tikz = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (1.5, 3);\n"
            "\\coordinate (B) at (1.5, 0.5);\n"
            "\\coordinate (a1) at (0, 3);\n"
            "\\coordinate (a2) at (5, 3);\n"
            "\\coordinate (b1) at (0, 0.5);\n"
            "\\coordinate (b2) at (5, 0.5);\n"
            "\\coordinate (c1) at (1.5, 3.7);\n"
            "\\coordinate (c2) at (1.5, -0.2);\n"
            "\\coordinate (I) at (3.2, 1.75);\n"
            "\\coordinate (m) at (4.2, 1.0);\n"
            "\\coordinate (n) at (4.2, 2.5);\n"
            "\\draw[line width=1pt] (a1)--(a2) node[right] {$a$};\n"
            "\\draw[line width=1pt] (b1)--(b2) node[right] {$b$};\n"
            "\\draw[line width=1pt] (c1)--(c2) node[below] {$c$};\n"
            "\\draw[line width=1pt] (A)--(m) node[right] {$m$};\n"
            "\\draw[line width=1pt] (B)--(n) node[right] {$n$};\n"
            "\\fill (A) circle (1pt) node[above left] {$A$};\n"
            "\\fill (B) circle (1pt) node[below left] {$B$};\n"
            "\\fill (I) circle (1pt) node[right] {$I$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho đường thẳng $c$ cắt hai đường thẳng $a$ và $b$ lần lượt tại $A$ và $B$ tạo thành cặp góc trong cùng phía $\\widehat{A_1}$ và $\\widehat{B_1}$ (nằm cùng phía bên phải đường thẳng $c$). Gọi $Am$ và $Bn$ lần lượt là tia phân giác của $\\widehat{A_1}$ và $\\widehat{B_1}$, hai tia này cắt nhau tại $I$. Biết rằng $\\widehat{mAB} = %s^\\circ$ và $\\widehat{nBA} = %s^\\circ$ (như hình vẽ).\\\\
            a) Tính tổng số đo hai góc trong cùng phía $\\widehat{A_1} + \\widehat{B_1}$.\\\\
            b) Chứng minh rằng $a // b$.%s'''
            % (goc_mAB, goc_nBA, tikz)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì $Am$ là tia phân giác của $\\widehat{A_1}$ nên: $\\widehat{A_1} = 2\\widehat{mAB} = 2 \\cdot %s^\\circ = %s^\\circ$.\\\\
            Vì $Bn$ là tia phân giác của $\\widehat{B_1}$ nên: $\\widehat{B_1} = 2\\widehat{nBA} = 2 \\cdot %s^\\circ = %s^\\circ$.\\\\
            Vậy tổng số đo hai góc trong cùng phía là: $\\widehat{A_1} + \\widehat{B_1} = %s^\\circ + %s^\\circ = 180^\\circ$.
            \\item Gọi $Ax$ là tia đối của tia chứa cạnh tạo nên góc $\\widehat{A_1}$ trên đường thẳng $a$. Khi đó $\\widehat{xAB}$ và $\\widehat{A_1}$ là hai góc kề bù nên: $\\widehat{xAB} + \\widehat{A_1} = 180^\\circ$.\\\\
            Mà $\\widehat{A_1} + \\widehat{B_1} = 180^\\circ$ nên suy ra $\\widehat{xAB} = \\widehat{B_1}$ (cùng bằng $%s^\\circ$).\\\\
            Vì $\\widehat{xAB}$ và $\\widehat{B_1}$ là hai góc so le trong bằng nhau nên theo dấu hiệu nhận biết hai đường thẳng song song, ta suy ra $a // b$.
            \\end{enumEX}'''
            % (goc_mAB, goc_A1, goc_nBA, goc_B1, goc_A1, goc_B1, goc_B1)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

if __name__ == '__main__':
    print(bt_dang9_p4_b4_c3_hh7(None))
