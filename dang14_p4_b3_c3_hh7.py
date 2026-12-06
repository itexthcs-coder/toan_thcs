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

def bt_dang14_p4_b3_c3_hh7(self):
    # Dạng 14: Tính số đo góc có cạnh tương ứng song song và cùng chiều
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_o = randint(40, 75)
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (X) at (6,0);\n'
            '\\coordinate (Y) at (3.5,3.5);\n'
            '\\coordinate (A) at (2.4,1.2);\n'
            '\\coordinate (M) at (6,1.2);\n'
            '\\coordinate (N) at (4.7,3.5);\n'
            '\\coordinate (K) at (1.2,0);\n'
            '\\draw[line width=1pt] (X)--(O)--(Y) (M)--(A)--(N);\n'
            '\\draw[line width=1pt, dashed] (A)--(K);\n'
            '\\fill (O) circle (1pt) node[below left] {$O$};\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (K) circle (1pt) node[below] {$K$};\n'
            '\\node[right] at (X) {$x$};\n'
            '\\node[above] at (Y) {$y$};\n'
            '\\node[right] at (M) {$m$};\n'
            '\\node[above] at (N) {$n$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho góc nhọn $\\widehat{xOy} = %s^\\circ$. Lấy điểm $A$ nằm trong góc $\\widehat{xOy}$. Qua $A$ vẽ tia $Am$ song song và cùng chiều với tia $Ox$, vẽ tia $An$ song song và cùng chiều với tia $Oy$. Kéo dài tia đối của tia $An$ cắt tia $Ox$ tại $K$ (như hình vẽ). Tính số đo $\\widehat{mAn}$.\\\\
%s'''
            % (goc_o, tikz_hinh)
        )
        
        loigiai = (
            '''Vì đường thẳng $An$ song song với đường thẳng $Oy$ nên $AK // Oy$.\\\\
'
            'Suy ra $\\widehat{AKx} = \\widehat{xOy} = %s^\\circ$ (hai góc đồng vị).\\\\
'
            'Mặt khác, tia $Am$ song song với tia $Ox$ nên $Am // Kx$.\\\\
'
            'Suy ra $\\widehat{mAn} = \\widehat{AKx} = %s^\\circ$ (hai góc đồng vị).\\\\
'
            'Vậy $\\widehat{mAn} = %s^\\circ$.'''
            % (goc_o, goc_o, goc_o)
        )

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage} \n\n')
    return content
