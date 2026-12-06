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

def bt_dang18_p4_b3_c3_hh7(self):
    # Dạng 18: Ứng dụng thực tế - Giải thích nguyên lý kính tiềm vọng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_nghieng = 45
        goc_vuong = 90
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (S) at (0,3.2);\n'
            '\\coordinate (A) at (2.5,3.2);\n'
            '\\coordinate (B) at (2.5,0.8);\n'
            '\\coordinate (M) at (5,0.8);\n'
            '\\coordinate (G1A) at (1.8,2.5);\n'
            '\\coordinate (G1B) at (3.2,3.9);\n'
            '\\coordinate (G2A) at (1.8,0.1);\n'
            '\\coordinate (G2B) at (3.2,1.5);\n'
            '\\draw[line width=1pt] (S)--(A)--(B)--(M);\n'
            '\\draw[line width=1pt, dashed] (G1A)--(G1B) (G2A)--(G2B);\n'
            '\\fill (S) circle (1pt) node[left] {$S$};\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\fill (M) circle (1pt) node[right] {$M$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Trong một ống kính tiềm vọng đơn giản, hai gương phẳng được đặt song song với nhau và nghiêng một góc $%s^\\circ$ so với trục thẳng đứng $AB$. Một tia sáng chiếu theo phương nằm ngang $SA$ đi tới gương trên tại $A$, bị phản xạ vuông góc ($\\widehat{SAB} = %s^\\circ$) đi thẳng đứng xuống gương dưới tại $B$, rồi tiếp tục phản xạ vuông góc ($\\widehat{ABM} = %s^\\circ$) đi ra mắt người quan sát theo tia $BM$ (như hình vẽ). Dựa vào dấu hiệu nhận biết và tính chất của hai đường thẳng song song, hãy giải thích vì sao tia sáng đi ra $BM$ luôn song song với tia sáng đi vào $SA$.\\\\
%s'''
            % (goc_nghieng, goc_vuong, goc_vuong, tikz_hinh)
        )
        
        loigiai = (
            '''Theo đề bài, tia sáng phản xạ tại hai gương tạo thành các góc vuông:\\\\
'
            '$\\widehat{SAB} = %s^\\circ$ và $\\widehat{ABM} = %s^\\circ$.\\\\
'
            'Suy ra $\\widehat{SAB} = \\widehat{ABM} = %s^\\circ$.\\\\
'
            'Mặt khác, trên hình vẽ hai góc $\\widehat{SAB}$ và $\\widehat{ABM}$ nằm ở vị trí so le trong đối với hai đường thẳng $SA, BM$ và cát tuyến $AB$.\\\\
'
            'Do đó $SA // BM$ (dấu hiệu nhận biết hai đường thẳng song song).\\\\
'
            'Vậy tia sáng đi ra khỏi gương dưới luôn song song với tia sáng đi vào gương trên.'''
            % (goc_vuong, goc_vuong, goc_vuong)
        )

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage} \n\n')
    return content
