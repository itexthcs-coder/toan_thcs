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
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang1_p4_b3_c3_hh7(self):
    # Dạng 1: Kẻ đường phụ song song (Dạng chữ M)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_a = randint(25, 55)
        goc_b = randint(25, 60)
        goc_c = goc_a + goc_b
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,3);\n'
            '\\coordinate (X) at (5,3);\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (Y) at (5,0);\n'
            '\\coordinate (C) at (2.8,1.6);\n'
            '\\coordinate (Z) at (5,1.6);\n'
            '\\draw[line width=1pt] (A)--(X) (B)--(Y) (A)--(C)--(B);\n'
            '\\draw[line width=1pt, dashed] (C)--(Z);\n'
            '\\fill (A) circle (1pt) node[left] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[left] {$C$};\n'
            '\\node[right] at (X) {$x$};\n'
            '\\node[right] at (Y) {$y$};\n'
            '\\node[right] at (Z) {$z$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho hai tia $Ax$ và $By$ song song với nhau và nằm cùng phía đối với đường thẳng $AB$. Lấy điểm $C$ nằm trong miền giữa hai tia $Ax$ và $By$ sao cho $\\widehat{CAx} = %s^\\circ$ và $\\widehat{CBy} = %s^\\circ$. Kẻ tia $Cz$ đi qua $C$ và song song với $Ax$ (như hình vẽ). Tính số đo $\\widehat{ACB}$.
%s'''
            % (goc_a, goc_b, tikz_hinh)
        )
        
        loigiai = (
            '''Qua điểm $C$ kẻ tia $Cz // Ax$ sao cho tia $Cz$ nằm trong miền trong của $\\widehat{ACB}$.\\\\
'
            'Vì $Cz // Ax$ nên $\\widehat{ACz} = \\widehat{CAx} = %s^\\circ$ (hai góc so le trong).\\\\
'
            'Ta có $Ax // By$ và $Cz // Ax$ nên $Cz // By$ (hai đường thẳng phân biệt cùng song song với một đường thẳng thứ ba thì chúng song song với nhau).\\\\
'
            'Suy ra $\\widehat{BCz} = \\widehat{CBy} = %s^\\circ$ (hai góc so le trong).\\\\
'
            'Vì tia $Cz$ nằm giữa hai tia $CA$ và $CB$ nên:\\\\
'
            '$\\widehat{ACB} = \\widehat{ACz} + \\widehat{BCz} = %s^\\circ + %s^\\circ = %s^\\circ$.\\\\
'
            'Vậy $\\widehat{ACB} = %s^\\circ$.'''
            % (goc_a, goc_b, goc_a, goc_b, goc_c, goc_c)
        )

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage} \n\n')
    return content
