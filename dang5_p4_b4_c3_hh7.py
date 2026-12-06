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

def bt_dang5_p4_b4_c3_hh7(self):
    # Dạng 5: Chứng minh hai tia phân giác của hai góc đối đỉnh là hai tia đối nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc = random.choice([50, 60, 70, 80, 100, 110, 120])
        nua_goc = goc // 2
        
        tikz = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (2.5, 1.5);\n"
            "\\coordinate (x) at (5, 1.5);\n"
            "\\coordinate (x1) at (0, 1.5);\n"
            "\\coordinate (y) at (4.2, 3.0);\n"
            "\\coordinate (y1) at (0.8, 0.0);\n"
            "\\coordinate (m) at (4.8, 2.5);\n"
            "\\coordinate (n) at (0.2, 0.5);\n"
            "\\draw[line width=1pt] (x1)--(x) node[right] {$x$};\n"
            "\\draw[line width=1pt] (y1)--(y) node[above right] {$y$};\n"
            "\\draw[line width=1pt, dashed] (n)--(m);\n"
            "\\draw[line width=1pt] (O)--(m) node[right] {$m$};\n"
            "\\draw[line width=1pt] (O)--(n) node[left] {$n$};\n"
            "\\node[left] at (x1) {$x'$};\n"
            "\\node[below left] at (y1) {$y'$};\n"
            "\\fill (O) circle (1pt) node[above left] {$O$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho hai đường thẳng $xx'$ và $yy'$ cắt nhau tại $O$ sao cho $\\widehat{xOy} = %s^\\circ$. Gọi $Om$ là tia phân giác của $\\widehat{xOy}$ và $On$ là tia phân giác của $\\widehat{x'Oy'}$.\\\\
            a) Tính số đo $\\widehat{mOy}$ và $\\widehat{x'On}$.\\\\
            b) Chứng minh rằng $Om$ và $On$ là hai tia đối nhau.%s'''
            % (goc, tikz)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì $Om$ là tia phân giác của $\\widehat{xOy}$ nên:\\\\
            $\\widehat{mOy} = \\dfrac{1}{2}\\widehat{xOy} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.\\\\
            Vì $\\widehat{xOy}$ và $\\widehat{x'Oy'}$ là hai góc đối đỉnh nên $\\widehat{x'Oy'} = \\widehat{xOy} = %s^\\circ$.\\\\
            Vì $On$ là tia phân giác của $\\widehat{x'Oy'}$ nên:\\\\
            $\\widehat{x'On} = \\dfrac{1}{2}\\widehat{x'Oy'} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.
            \\item Ta có $\\widehat{xOy}$ và $\\widehat{yOx'}$ là hai góc kề bù nên:\\\\
            $\\widehat{xOy} + \\widehat{yOx'} = 180^\\circ \\Rightarrow \\widehat{yOx'} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
            Xét tổng số đo ba góc kề nhau $\\widehat{mOy}$, $\\widehat{yOx'}$ và $\\widehat{x'On}$:\\\\
            $\\widehat{mOn} = \\widehat{mOy} + \\widehat{yOx'} + \\widehat{x'On} = %s^\\circ + %s^\\circ + %s^\\circ = 180^\\circ$.\\\\
            Vì $\\widehat{mOn} = 180^\\circ$ là góc bẹt nên $Om$ và $On$ là hai tia đối nhau.
            \\end{enumEX}'''
            % (goc, nua_goc, goc, goc, nua_goc, goc, 180 - goc, nua_goc, 180 - goc, nua_goc)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

if __name__ == '__main__':
    print(bt_dang5_p4_b4_c3_hh7(None))
