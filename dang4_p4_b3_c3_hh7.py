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

def bt_dang4_p4_b3_c3_hh7(self):
    # Dạng 4: Tính góc tạo bởi hai tia phân giác của hai góc trong cùng phía
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_nik = random.choice([70, 80, 100, 110, 120, 130])
        goc_qki = 180 - goc_nik
        nua_nik = goc_nik // 2
        nua_qki = goc_qki // 2
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (M) at (0,3);\n'
            '\\coordinate (N) at (6,3);\n'
            '\\coordinate (P) at (0,0);\n'
            '\\coordinate (Q) at (6,0);\n'
            '\\coordinate (I) at (2.2,3);\n'
            '\\coordinate (K) at (3.2,0);\n'
            '\\coordinate (X) at (1.7,4.2);\n'
            '\\coordinate (Y) at (3.7,-1.2);\n'
            '\\coordinate (O) at (4.5,1.6);\n'
            '\\draw[line width=1pt] (M)--(N) (P)--(Q) (X)--(Y) (I)--(O)--(K);\n'
            '\\fill (I) circle (1pt) node[above right] {$I$};\n'
            '\\fill (K) circle (1pt) node[below right] {$K$};\n'
            '\\fill (O) circle (1pt) node[right] {$O$};\n'
            '\\node[left] at (M) {$m$};\n'
            '\\node[right] at (N) {$n$};\n'
            '\\node[left] at (P) {$p$};\n'
            '\\node[right] at (Q) {$q$};\n'
            '\\node[above] at (X) {$x$};\n'
            '\\node[below] at (Y) {$y$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Hai đường thẳng $mn$ và $pq$ song song với nhau bị cắt bởi đường thẳng $xy$ lần lượt tại $I$ và $K$. Biết $\\widehat{nIK} = %s^\\circ$. Tia phân giác của $\\widehat{nIK}$ và tia phân giác của $\\widehat{qKI}$ cắt nhau tại $O$. Tính số đo $\\widehat{IOK}$.\\\\
%s'''
            % (goc_nik, tikz_hinh)
        )
        
        loigiai = (
            '''Vì $mn // pq$ nên $\\widehat{mIK} = \\widehat{qKI}$ (hai góc so le trong).\\\\
'
            'Mà $\\widehat{mIK} + \\widehat{nIK} = 180^\\circ$ (hai góc kề bù), suy ra:\\\\
'
            '$\\widehat{qKI} = 180^\\circ - \\widehat{nIK} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
'
            'Vì $IO$ là tia phân giác của $\\widehat{nIK}$ nên:\\\\
'
            '$\\widehat{OIK} = \\dfrac{1}{2} \\widehat{nIK} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.\\\\
'
            'Vì $KO$ là tia phân giác của $\\widehat{qKI}$ nên:\\\\
'
            '$\\widehat{OKI} = \\dfrac{1}{2} \\widehat{qKI} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.\\\\
'
            'Xét $\\triangle IOK$, tổng ba góc trong một tam giác bằng $180^\\circ$, do đó:\\\\
'
            '$\\widehat{IOK} = 180^\\circ - (\\widehat{OIK} + \\widehat{OKI}) = 180^\\circ - (%s^\\circ + %s^\\circ) = 90^\\circ$.\\\\
'
            'Vậy $\\widehat{IOK} = 90^\\circ$.'''
            % (goc_nik, goc_qki, goc_nik, nua_nik, goc_qki, nua_qki, nua_nik, nua_qki)
        )

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage} \n\n')
    return content
