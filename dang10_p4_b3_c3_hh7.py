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

def bt_dang10_p4_b3_c3_hh7(self):
    # Dạng 10: Tính tổng góc trên hệ thống ba đường thẳng song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_dab = randint(55, 75)
        goc_cfe = randint(105, 130)
        goc_bef = 180 - goc_cfe
        tong = goc_dab + goc_bef
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A1) at (0,4);\n'
            '\\coordinate (A2) at (6.5,4);\n'
            '\\coordinate (B1) at (0,2);\n'
            '\\coordinate (B2) at (6.5,2);\n'
            '\\coordinate (C1) at (0,0);\n'
            '\\coordinate (C2) at (6.5,0);\n'
            '\\coordinate (A) at (1.5,4);\n'
            '\\coordinate (B) at (2.2,2);\n'
            '\\coordinate (C) at (2.9,0);\n'
            '\\coordinate (D) at (4.8,4);\n'
            '\\coordinate (E) at (4.1,2);\n'
            '\\coordinate (F) at (3.4,0);\n'
            '\\draw[line width=1pt] (A1)--(A2) (B1)--(B2) (C1)--(C2) (A)--(C) (D)--(F) (B)--(E);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\fill (D) circle (1pt) node[above] {$D$};\n'
            '\\fill (E) circle (1pt) node[above right] {$E$};\n'
            '\\fill (F) circle (1pt) node[below] {$F$};\n'
            '\\node[left] at (A1) {$a$};\n'
            '\\node[left] at (B1) {$b$};\n'
            '\\node[left] at (C1) {$c$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho ba đường thẳng $a, b, c$ đôi một song song với nhau ($b$ nằm giữa $a$ và $c$). Đường thẳng $d$ cắt $a, b, c$ lần lượt tại $A, B, C$; đường thẳng $d\'$ cắt $a, b, c$ lần lượt tại $D, E, F$ (như hình vẽ). Biết $\\widehat{DAB} = %s^\\circ$ và $\\widehat{CFE} = %s^\\circ$. Tính số đo $\\widehat{ABE}$, $\\widehat{BEF}$ và tổng $\\widehat{ABE} + \\widehat{BEF}$.\\\\
%s'''
            % (goc_dab, goc_cfe, tikz_hinh)
        )
        
        loigiai = (
            '''Vì $a // b$ nên $\\widehat{ABE} = \\widehat{DAB} = %s^\\circ$ (hai góc so le trong).\\\\
'
            'Gọi tia đối của tia $FE$ trên đường thẳng $c$ là tia $Fc\'$ (hướng về phía phải).\\\\
'
            'Vì $b // c$ nên $\\widehat{BEF} = \\widehat{c\'FE}$ (hai góc so le trong).\\\\
'
            'Mà $\\widehat{CFE} + \\widehat{c\'FE} = 180^\\circ$ (hai góc kề bù), suy ra:\\\\
'
            '$\\widehat{BEF} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
'
            'Vậy tổng số đo hai góc là:\\\\
'
            '$\\widehat{ABE} + \\widehat{BEF} = %s^\\circ + %s^\\circ = %s^\\circ$.'''
            % (goc_dab, goc_cfe, goc_bef, goc_dab, goc_bef, tong)
        )

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage} \n\n')
    return content
