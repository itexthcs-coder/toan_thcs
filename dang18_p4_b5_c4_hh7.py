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

def bt_dang18_p4_b5_c4_hh7(self):
    # Dạng 18 (Ứng dụng thực tế): Ứng dụng trục đối xứng của đường trung trực trong đường đi tia sáng phản xạ
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        si = random.randint(25, 60)
        ia = random.randint(30, 75)
        tong_qd = si + ia

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (d1) at (-0.6,0);\n'
            '\\coordinate (d2) at (5.6,0);\n'
            '\\coordinate (O) at (4.0,0);\n'
            '\\coordinate (A) at (4.0,1.8);\n'
            '\\coordinate (B) at (4.0,-1.8);\n'
            '\\coordinate (S) at (0.8,2.2);\n'
            '\\coordinate (I) at (2.24,0);\n'
            '\\draw[line width=1pt] (d1)--(d2) (S)--(I) (I)--(A) (A)--(B);\n'
            '\\draw[line width=1pt, dashed] (I)--(B);\n'
            '\\fill (O) circle (1pt) node[above right] {$O$};\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (S) circle (1pt) node[above] {$S$};\n'
            '\\fill (I) circle (1pt) node[below left] {$I$};\n'
            '\\node[right] at (d2) {$d$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Thành phần quang học} & \\textbf{Tính chất hình học} & \\textbf{Thông số} \\\\ \\hline\n'
            'Gương phẳng $d$ & Đường trung trực của $AB$ tại $O$ & $d \\perp AB$, $OA = OB$ \\\\ \\hline\n'
            'Điểm tới $I \\in d$ & Cách đều $A$ và $B$ & $IA = IB = %s\\text{ cm}$ \\\\ \\hline\n'
            'Quãng đường tia sáng & $SI + IA = SI + IB = SB$ (khi $S, I, B$ thẳng hàng) & $%s + %s = %s\\text{ cm}$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (ia, si, ia, tong_qd)

        noidungcauhoi = (
            'Trong một phòng thí nghiệm quang học, hai cảm biến $A$ và $B$ được đặt đối xứng nhau qua một tấm gương phẳng đặt dọc theo đường thẳng $d$ '
            '(tức là đường thẳng $d$ là đường trung trực của đoạn thẳng $AB$ tại trung điểm $O$). '
            'Một tia laser chiếu từ nguồn $S$ (nằm cùng phía với $A$ so với gương $d$) đến điểm $I$ trên mặt gương, sau đó phản xạ đi qua cảm biến $A$ sao cho ba điểm $S, I, B$ thẳng hàng.\\\\*\n'
            'a) Chứng minh rằng tam giác $IAB$ cân tại $I$ và tia gương $IO$ là tia phân giác của góc $AIB$, từ đó suy ra góc tạo bởi tia phản xạ $IA$ với mặt gương $d$ bằng góc tạo bởi tia tới $SI$ với mặt gương $d$.\\\\*\n'
            'b) Biết khoảng cách từ nguồn $S$ đến điểm tới $I$ là $%s\\text{ cm}$ và từ điểm tới $I$ đến cảm biến $A$ là $%s\\text{ cm}$. '
            'Tính khoảng cách $SB$ từ nguồn laser $S$ đến cảm biến $B$.\n%s'
        ) % (si, ia, tikz_hinh)

        loigiai = (
            '%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì điểm $I$ nằm trên đường trung trực $d$ của đoạn thẳng $AB$ nên $IA = IB$, suy ra tam giác $IAB$ cân tại $I$.\\\\*\n'
            'Xét hai tam giác vuông $IOA$ và $IOB$ (cùng vuông tại $O$) có:\\\\*\n'
            '- $IO$ là cạnh chung;\\\\*\n'
            '- $OA = OB$ (do $O$ là trung điểm của $AB$).\\\\*\n'
            'Vậy $\\triangle IOA = \\triangle IOB$ (hai cạnh góc vuông), suy ra $\\widehat{AIO} = \\widehat{BIO}$ (hai góc tương ứng).\\\\*\n'
            'Gọi $Ix$ là tia đối của tia $IO$. Vì ba điểm $S, I, B$ thẳng hàng nên $\\widehat{SIx} = \\widehat{BIO}$ (hai góc đối đỉnh).\\\\*\n'
            'Suy ra $\\widehat{AIO} = \\widehat{SIx}$, tức là góc tạo bởi tia phản xạ $IA$ và tia tới $SI$ với mặt gương $d$ bằng nhau.\n'
            '\\item Vì $I$ nằm trên đường trung trực của $AB$ nên $IB = IA = %s\\text{ cm}$.\\\\*\n'
            'Vì ba điểm $S, I, B$ thẳng hàng và điểm $I$ nằm giữa hai điểm $S, B$ (do $S$ và $B$ nằm ở hai phía đối nhau của đường thẳng $d$) nên:\\\\*\n'
            '$SB = SI + IB = SI + IA = %s + %s = %s\\text{ cm}$.\n'
            '\\end{enumEX}'
        ) % (bang_tom_tat, ia, si, ia, tong_qd)

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
