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

def bt_dang8_p4_b3_c3_hh7(self):
    # Dạng 8: Tính góc dựa trên tỉ số hai góc trong cùng phía hoặc kề bù
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([2, 3, 4, 5])
        goc_nho = 180 // (k + 1)
        goc_lon = 180 - goc_nho
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (X1) at (0,3);\n'
            '\\coordinate (X2) at (6,3);\n'
            '\\coordinate (Y1) at (0,0);\n'
            '\\coordinate (Y2) at (6,0);\n'
            '\\coordinate (U) at (2.3,3);\n'
            '\\coordinate (V) at (3.7,0);\n'
            '\\coordinate (Z1) at (1.5,4.2);\n'
            '\\coordinate (Z2) at (4.5,-1.2);\n'
            '\\draw[line width=1pt] (X1)--(X2) (Y1)--(Y2) (Z1)--(Z2);\n'
            '\\fill (U) circle (1pt) node[above right] {$U$};\n'
            '\\fill (V) circle (1pt) node[below left] {$V$};\n'
            '\\node[left] at (X1) {$x$};\n'
            '\\node[right] at (X2) {$x\'$};\n'
            '\\node[left] at (Y1) {$y$};\n'
            '\\node[right] at (Y2) {$y\'$};\n'
            '\\node[above] at (Z1) {$z$};\n'
            '\\node[below] at (Z2) {$z\'$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho đường thẳng $zz\'$ cắt hai đường thẳng song song $xx\'$ và $yy\'$ lần lượt tại $U$ và $V$. Biết rằng số đo $\\widehat{x\'UV}$ gấp $%s$ lần số đo $\\widehat{UVy\'}$. Tính số đo của hai góc $\\widehat{x\'UV}$ và $\\widehat{UVy\'}$.\\\\
%s'''
            % (k, tikz_hinh)
        )
        
        loigiai = (
            '''Vì $xx\' // yy\'$ nên $\\widehat{xUV} = \\widehat{UVy\'}$ (hai góc so le trong).\\\\
'
            'Mặt khác, $\\widehat{xUV} + \\widehat{x\'UV} = 180^\\circ$ (hai góc kề bù), suy ra:\\\\
'
            '$\\widehat{x\'UV} + \\widehat{UVy\'} = 180^\\circ$.\\\\
'
            'Theo đề bài, $\\widehat{x\'UV} = %s \\cdot \\widehat{UVy\'}$, thay vào hệ thức trên ta được:\\\\
'
            '$%s \\cdot \\widehat{UVy\'} + \\widehat{UVy\'} = 180^\\circ \\Rightarrow %s \\cdot \\widehat{UVy\'} = 180^\\circ$.\\\\
'
            'Suy ra $\\widehat{UVy\'} = \\dfrac{180^\\circ}{%s} = %s^\\circ$.\\\\
'
            'Từ đó tính được $\\widehat{x\'UV} = %s \\cdot %s^\\circ = %s^\\circ$.\\\\
'
            'Vậy $\\widehat{x\'UV} = %s^\\circ$ và $\\widehat{UVy\'} = %s^\\circ$.'''
            % (k, k, k + 1, k + 1, goc_nho, k, goc_nho, goc_lon, goc_lon, goc_nho)
        )

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage} \n\n')
    return content
