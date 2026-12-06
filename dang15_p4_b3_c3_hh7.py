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

def bt_dang15_p4_b3_c3_hh7(self):
    # Dạng 15: Tính số đo góc có cạnh tương ứng song song và ngược chiều
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_i = randint(110, 145)
        goc_bu = 180 - goc_i
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (I) at (2.5,2.5);\n'
            '\\coordinate (U) at (6.5,2.5);\n'
            '\\coordinate (V) at (0.8,4.2);\n'
            '\\coordinate (K) at (4.2,1.0);\n'
            '\\coordinate (P) at (0.2,1.0);\n'
            '\\coordinate (Q) at (5.7,-0.5);\n'
            '\\coordinate (E) at (2.7,2.5);\n'
            '\\draw[line width=1pt] (U)--(I)--(V) (P)--(K)--(Q);\n'
            '\\draw[line width=1pt, dashed] (K)--(E);\n'
            '\\fill (I) circle (1pt) node[below left] {$I$};\n'
            '\\fill (K) circle (1pt) node[above right] {$K$};\n'
            '\\fill (E) circle (1pt) node[above] {$E$};\n'
            '\\node[right] at (U) {$u$};\n'
            '\\node[above left] at (V) {$v$};\n'
            '\\node[left] at (P) {$p$};\n'
            '\\node[below right] at (Q) {$q$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho góc tù $\\widehat{uIv} = %s^\\circ$. Lấy điểm $K$ nằm ngoài góc $\\widehat{uIv}$. Qua $K$ vẽ tia $Kp$ song song và ngược chiều với tia $Iu$, vẽ tia $Kq$ song song và ngược chiều với tia $Iv$. Kéo dài tia đối của tia $Kq$ cắt tia $Iu$ tại $E$ (như hình vẽ). Tính số đo $\\widehat{pKq}$.\\\\
%s'''
            % (goc_i, tikz_hinh)
        )
        
        loigiai = (
            '''Vì đường thẳng $Kq$ song song với đường thẳng $Iv$ nên $KE // Iv$.\\\\
'
            'Suy ra $\\widehat{uEK} = \\widehat{uIv} = %s^\\circ$ (hai góc đồng vị).\\\\
'
            'Mặt khác, tia $Kp$ song song và ngược chiều với tia $Iu$ nên $Kp // Eu$.\\\\
'
            'Suy ra $\\widehat{pKE} = \\widehat{IEK}$ (hai góc so le trong).\\\\
'
            'Mà $\\widehat{IEK} + \\widehat{uEK} = 180^\\circ$ (hai góc kề bù), do đó:\\\\
'
            '$\\widehat{pKE} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
'
            'Lại có $\\widehat{pKE}$ và $\\widehat{pKq}$ là hai góc kề bù (vì $KE$ và $Kq$ là hai tia đối nhau), nên:\\\\
'
            '$\\widehat{pKq} = 180^\\circ - \\widehat{pKE} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
'
            'Vậy $\\widehat{pKq} = %s^\\circ$.'''
            % (goc_i, goc_i, goc_bu, goc_bu, goc_i, goc_i)
        )

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage} \n\n')
    return content
