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

def bt_dang9_p4_b3_c3_hh7(self):
    # Dạng 9: Tìm số đo hai góc khi biết hiệu số đo của chúng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        hieu = random.choice([20, 30, 40, 50, 60, 70, 80])
        goc_lon = (180 + hieu) // 2
        goc_nho = 180 - goc_lon
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (U1) at (0,3);\n'
            '\\coordinate (U2) at (6,3);\n'
            '\\coordinate (V1) at (0,0);\n'
            '\\coordinate (V2) at (6,0);\n'
            '\\coordinate (G) at (2.4,3);\n'
            '\\coordinate (H) at (3.6,0);\n'
            '\\coordinate (T1) at (1.8,4.2);\n'
            '\\coordinate (T2) at (4.2,-1.2);\n'
            '\\draw[line width=1pt] (U1)--(U2) (V1)--(V2) (T1)--(T2);\n'
            '\\fill (G) circle (1pt) node[above right] {$G$};\n'
            '\\fill (H) circle (1pt) node[below left] {$H$};\n'
            '\\node[left] at (U1) {$u$};\n'
            '\\node[right] at (U2) {$u\'$};\n'
            '\\node[left] at (V1) {$v$};\n'
            '\\node[right] at (V2) {$v\'$};\n'
            '\\node[above] at (T1) {$t$};\n'
            '\\node[below] at (T2) {$t\'$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Đường thẳng $tt\'$ cắt hai đường thẳng song song $uu\'$ và $vv\'$ lần lượt tại hai điểm $G$ và $H$. Biết hiệu số đo giữa góc tù $\\widehat{u\'GH}$ và góc nhọn $\\widehat{GHv\'}$ là $%s^\\circ$. Tìm số đo của mỗi góc $\\widehat{u\'GH}$ và $\\widehat{GHv\'}$.\\\\
%s'''
            % (hieu, tikz_hinh)
        )
        
        loigiai = (
            '''Vì $uu\' // vv\'$ nên $\\widehat{uGH} = \\widehat{GHv\'}$ (hai góc so le trong).\\\\
'
            'Ta có $\\widehat{uGH} + \\widehat{u\'GH} = 180^\\circ$ (hai góc kề bù), suy ra:\\\\
'
            '$\\widehat{u\'GH} + \\widehat{GHv\'} = 180^\\circ$ (1).\\\\
'
            'Theo giả thiết, hiệu số đo hai góc là $%s^\\circ$ nên:\\\\
'
            '$\\widehat{u\'GH} - \\widehat{GHv\'} = %s^\\circ$ (2).\\\\
'
            'Cộng vế theo vế của (1) và (2) ta được:\\\\
'
            '$2 \\cdot \\widehat{u\'GH} = 180^\\circ + %s^\\circ = %s^\\circ \\Rightarrow \\widehat{u\'GH} = %s^\\circ$.\\\\
'
            'Suy ra $\\widehat{GHv\'} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
'
            'Vậy $\\widehat{u\'GH} = %s^\\circ$ và $\\widehat{GHv\'} = %s^\\circ$.'''
            % (hieu, hieu, hieu, 180 + hieu, goc_lon, goc_lon, goc_nho, goc_lon, goc_nho)
        )

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage} \n\n')
    return content
