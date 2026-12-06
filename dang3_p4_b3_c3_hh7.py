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

def bt_dang3_p4_b3_c3_hh7(self):
    # Dạng 3: Tia phân giác của cặp góc so le trong
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_so_le = random.choice([50, 60, 70, 80, 100, 110, 120])
        goc_nua = goc_so_le // 2
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A1) at (0,3);\n'
            '\\coordinate (A2) at (6,3);\n'
            '\\coordinate (B1) at (0,0);\n'
            '\\coordinate (B2) at (6,0);\n'
            '\\coordinate (E) at (2,3);\n'
            '\\coordinate (F) at (4,0);\n'
            '\\coordinate (C1) at (1.2,4.2);\n'
            '\\coordinate (C2) at (4.8,-1.2);\n'
            '\\coordinate (M) at (4.5,1.8);\n'
            '\\coordinate (N) at (1.5,1.2);\n'
            '\\draw[line width=1pt] (A1)--(A2) (B1)--(B2) (C1)--(C2) (E)--(M) (F)--(N);\n'
            '\\fill (E) circle (1pt) node[above left] {$E$};\n'
            '\\fill (F) circle (1pt) node[below right] {$F$};\n'
            '\\node[left] at (A1) {$a$};\n'
            '\\node[left] at (B1) {$b$};\n'
            '\\node[above right] at (C1) {$c$};\n'
            '\\node[right] at (M) {$m$};\n'
            '\\node[left] at (N) {$n$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho đường thẳng $c$ cắt hai đường thẳng song song $a$ và $b$ lần lượt tại $E$ và $F$ sao cho góc so le trong $\\widehat{a\'EF} = %s^\\circ$ (với tia $Ea\'$ hướng về phía phải). Vẽ tia phân giác $Em$ của $\\widehat{a\'EF}$ và tia phân giác $Fn$ của góc so le trong $\\widehat{bFE}$ (với tia $Fb$ hướng về phía trái). Tính số đo $\\widehat{mEF}$ và chứng minh rằng $Em // Fn$.
%s'''
            % (goc_so_le, tikz_hinh)
        )
        
        loigiai = (
            '''Vì $a // b$ nên hai góc so le trong bằng nhau, suy ra:\\\\
'
            '$\\widehat{bFE} = \\widehat{a\'EF} = %s^\\circ$.\\\\
'
            'Vì tia $Em$ là tia phân giác của $\\widehat{a\'EF}$ nên:\\\\
'
            '$\\widehat{mEF} = \\dfrac{1}{2} \\widehat{a\'EF} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.\\\\
'
            'Vì tia $Fn$ là tia phân giác của $\\widehat{bFE}$ nên:\\\\
'
            '$\\widehat{nFE} = \\dfrac{1}{2} \\widehat{bFE} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.\\\\
'
            'Suy ra $\\widehat{mEF} = \\widehat{nFE} = %s^\\circ$.\\\\
'
            'Mà hai góc $\\widehat{mEF}$ và $\\widehat{nFE}$ nằm ở vị trí so le trong đối với hai đường thẳng $Em, Fn$ và cát tuyến $EF$.\\\\
'
            'Do đó $Em // Fn$ (dấu hiệu nhận biết hai đường thẳng song song).'''
            % (goc_so_le, goc_so_le, goc_nua, goc_so_le, goc_nua, goc_nua)
        )

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage} \n\n')
    return content
