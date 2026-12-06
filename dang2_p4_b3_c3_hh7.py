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

def bt_dang2_p4_b3_c3_hh7(self):
    # Dạng 2: Kẻ đường phụ song song (Dạng chữ Z gấp khúc)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_m = randint(115, 145)
        goc_k = randint(70, 105)
        goc_m_bu = 180 - goc_m
        goc_n = goc_k - goc_m_bu
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (X1) at (0,3);\n'
            '\\coordinate (M) at (2.2,3);\n'
            '\\coordinate (X2) at (5.5,3);\n'
            '\\coordinate (Y1) at (0,0);\n'
            '\\coordinate (N) at (3.2,0);\n'
            '\\coordinate (Y2) at (5.5,0);\n'
            '\\coordinate (K) at (3.8,1.6);\n'
            '\\coordinate (Z1) at (1.5,1.6);\n'
            '\\coordinate (Z2) at (5.5,1.6);\n'
            '\\draw[line width=1pt] (X1)--(X2) (Y1)--(Y2) (M)--(K)--(N);\n'
            '\\draw[line width=1pt, dashed] (Z1)--(Z2);\n'
            '\\fill (M) circle (1pt) node[above] {$M$};\n'
            '\\fill (N) circle (1pt) node[below] {$N$};\n'
            '\\fill (K) circle (1pt) node[right] {$K$};\n'
            '\\node[left] at (X1) {$x$};\n'
            '\\node[right] at (X2) {$x\'$};\n'
            '\\node[left] at (Y1) {$y$};\n'
            '\\node[right] at (Y2) {$y\'$};\n'
            '\\node[left] at (Z1) {$z$};\n'
            '\\node[right] at (Z2) {$z\'$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho hai đường thẳng $xx\' // yy\'$. Lấy điểm $M \\in xx\'$, điểm $N \\in yy\'$ và điểm $K$ nằm giữa hai đường thẳng $xx\'$ và $yy\'$ sao cho $\\widehat{xMK} = %s^\\circ$ và $\\widehat{MKN} = %s^\\circ$. Tính số đo góc nhọn $\\widehat{KNy\'}$.\\\\
%s'''
            % (goc_m, goc_k, tikz_hinh)
        )
        
        loigiai = (
            '''Qua điểm $K$ kẻ đường thẳng $zz\' // xx\'$ (như hình vẽ).\\\\
'
            'Ta có $\\widehat{xMK} + \\widehat{KML} = 180^\\circ$ (hai góc kề bù, với tia $ML$ là tia $Mx\'$), suy ra:\\\\
'
            '$\\widehat{x\'MK} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
'
            'Vì $zz\' // xx\'$ nên $\\widehat{zKM} = \\widehat{x\'MK} = %s^\\circ$ (hai góc so le trong).\\\\
'
            'Do tia $Kz$ nằm giữa hai tia $KM$ và $KN$ nên:\\\\
'
            '$\\widehat{zKN} = \\widehat{MKN} - \\widehat{zKM} = %s^\\circ - %s^\\circ = %s^\\circ$.\\\\
'
            'Mặt khác, vì $xx\' // yy\'$ và $zz\' // xx\'$ nên $zz\' // yy\'$ (hai đường thẳng phân biệt cùng song song với đường thẳng thứ ba).\\\\
'
            'Suy ra $\\widehat{KNy\'} = \\widehat{zKN} = %s^\\circ$ (hai góc so le trong).\\\\
'
            'Vậy $\\widehat{KNy\'} = %s^\\circ$.'''
            % (goc_m, goc_m_bu, goc_m_bu, goc_k, goc_m_bu, goc_n, goc_n, goc_n)
        )

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage} \n\n')
    return content
