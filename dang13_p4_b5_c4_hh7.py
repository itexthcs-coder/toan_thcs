# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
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
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

def bt_dang13_p4_b5_c4_hh7(self):
    # Dạng 13: Bài toán quỹ tích điểm cách đều hai mút kết hợp tia phân giác của góc
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        oa = random.randint(3, 8)
        oc = oa + random.randint(3, 7)
        ac = oc - oa

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (x) at (5.5,2.2);\n'
            '\\coordinate (y) at (5.5,-2.2);\n'
            '\\coordinate (z) at (6.0,0);\n'
            '\\coordinate (A) at (2.5,1.0);\n'
            '\\coordinate (B) at (2.5,-1.0);\n'
            '\\coordinate (M) at (3.2,0);\n'
            '\\coordinate (D) at (4.375,1.75);\n'
            '\\coordinate (C) at (4.375,-1.75);\n'
            '\\draw[line width=1pt] (O)--(x) (O)--(y) (O)--(z) (A)--(C) (B)--(D) (C)--(D);\n'
            '\\fill (O) circle (1pt) node[left] {$O$};\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (M) circle (1pt) node[above left] {$M$};\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\fill (D) circle (1pt) node[above] {$D$};\n'
            '\\node[above right] at (x) {$x$};\n'
            '\\node[below right] at (y) {$y$};\n'
            '\\node[right] at (z) {$z$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Cặp tam giác} & \\textbf{Trường hợp bằng nhau} & \\textbf{Kết luận} \\\\ \\hline\n'
            '$\\triangle OAM$ và $\\triangle OBM$ & c.g.c ($OA=OB$, $\\widehat{AOM}=\\widehat{BOM}$, $OM$ chung) & $\\widehat{OAM} = \\widehat{OBM}$ \\\\ \\hline\n'
            '$\\triangle OAC$ và $\\triangle OBD$ & g.c.g ($\\widehat{O}$ chung, $OA=OB$, $\\widehat{OAC}=\\widehat{OBD}$) & $OC = OD = %s\\text{ cm}$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % oc

        noidungcauhoi = (
            'Cho góc nhọn $xOy$ có tia phân giác $Oz$. Trên tia $Ox$ lấy điểm $A$, trên tia $Oy$ lấy điểm $B$ sao cho $OA = OB = %s\\text{ cm}$. '
            'Lấy điểm $M$ nằm trên tia $Oz$ ($M$ nằm ngoài đoạn thẳng $AB$). Đường thẳng $AM$ cắt tia $Oy$ tại $C$, đường thẳng $BM$ cắt tia $Ox$ tại $D$.\\\\*\n'
            'a) Chứng minh rằng $\\triangle OAM = \\triangle OBM$ và $\\triangle OAC = \\triangle OBD$.\\\\*\n'
            'b) Biết $OC = %s\\text{ cm}$, hãy tính độ dài đoạn thẳng $AD$ và chứng minh rằng tia $Oz$ chứa đường trung trực của đoạn thẳng $CD$.\n%s'
        ) % (oa, oc, tikz_hinh)

        loigiai = (
            '%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $Oz$ là tia phân giác của $\\widehat{xOy}$ nên $\\widehat{AOM} = \\widehat{BOM}$.\\\\*\n'
            'Xét $\\triangle OAM$ và $\\triangle OBM$ có:\\\\*\n'
            '- $OA = OB$ (theo giả thiết);\\\\*\n'
            '- $\\widehat{AOM} = \\widehat{BOM}$ (chứng minh trên);\\\\*\n'
            '- $OM$ là cạnh chung.\\\\*\n'
            'Vậy $\\triangle OAM = \\triangle OBM$ (c.g.c), suy ra $\\widehat{OAM} = \\widehat{OBM}$ (hai góc tương ứng).\\\\*\n'
            'Xét $\\triangle OAC$ và $\\triangle OBD$ có:\\\\*\n'
            '- $\\widehat{AOC}$ là góc chung;\\\\*\n'
            '- $OA = OB$ (theo giả thiết);\\\\*\n'
            '- $\\widehat{OAC} = \\widehat{OBD}$ (do $\\widehat{OAM} = \\widehat{OBM}$).\\\\*\n'
            'Vậy $\\triangle OAC = \\triangle OBD$ (g.c.g).\n'
            '\\item Vì $\\triangle OAC = \\triangle OBD$ nên $OD = OC = %s\\text{ cm}$ (hai cạnh tương ứng).\\\\*\n'
            'Vì điểm $A$ nằm giữa hai điểm $O$ và $D$ nên: $AD = OD - OA = %s - %s = %s\\text{ cm}$.\\\\*\n'
            'Xét $\\triangle OMC$ và $\\triangle OMD$ có:\\\\*\n'
            '- $OC = OD$ (chứng minh trên);\\\\*\n'
            '- $\\widehat{MOC} = \\widehat{MOD}$ (do $Oz$ là tia phân giác của $\\widehat{xOy}$);\\\\*\n'
            '- $OM$ là cạnh chung.\\\\*\n'
            'Vậy $\\triangle OMC = \\triangle OMD$ (c.g.c), suy ra $MC = MD$ (hai cạnh tương ứng).\\\\*\n'
            'Ta có $OC = OD$ nên điểm $O$ nằm trên đường trung trực của đoạn thẳng $CD$; $MC = MD$ nên điểm $M$ nằm trên đường trung trực của đoạn thẳng $CD$.\\\\*\n'
            'Do đó đường thẳng $OM$ (chứa tia $Oz$) là đường trung trực của đoạn thẳng $CD$.\n'
            '\\end{enumEX}'
        ) % (bang_tom_tat, oc, oc, oa, ac)

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
