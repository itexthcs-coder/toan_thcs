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

def bt_dang10_p4_b5_c4_hh7(self):
    # Dạng 10: Quan hệ đường cao và đường trung trực trong tam giác cân mở rộng
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        bc = random.randint(4, 10)
        bm = random.randint(2, 5)
        ab = random.randint(bc // 2 + 3, bc + 5)

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (-1.5,0);\n'
            '\\coordinate (C) at (1.5,0);\n'
            '\\coordinate (M) at (-3.2,0);\n'
            '\\coordinate (N) at (3.2,0);\n'
            '\\coordinate (A) at (0,2.6);\n'
            '\\coordinate (H) at (-0.82,1.93);\n'
            '\\coordinate (K) at (0.82,1.93);\n'
            '\\coordinate (O) at (0,-1.1);\n'
            '\\draw[line width=1pt] (M)--(N) (A)--(B)--(C) (A)--(M) (A)--(N) (H)--(O) (K)--(O);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\fill (M) circle (1pt) node[below] {$M$};\n'
            '\\fill (N) circle (1pt) node[below] {$N$};\n'
            '\\fill (H) circle (1pt) node[above left] {$H$};\n'
            '\\fill (K) circle (1pt) node[above right] {$K$};\n'
            '\\fill (O) circle (1pt) node[below] {$O$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Cặp tam giác} & \\textbf{Trường hợp bằng nhau} & \\textbf{Hệ quả suy ra} \\\\ \\hline\n'
            '$\\triangle ABM$ và $\\triangle ACN$ & c.g.c ($AB=AC$, $\\widehat{ABM}=\\widehat{ACN}$, $BM=CN$) & $AM = AN$, $\\widehat{AMB} = \\widehat{ANC}$ \\\\ \\hline\n'
            '$\\triangle BHM$ và $\\triangle CKN$ & Cạnh huyền - góc nhọn ($BM=CN$, $\\widehat{HMB}=\\widehat{KNC}$) & $\\widehat{HBM} = \\widehat{KCN}$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác $ABC$ cân tại $A$ có cạnh bên $AB = %s\\text{ cm}$ và cạnh đáy $BC = %s\\text{ cm}$. '
            'Trên tia đối của tia $BC$ lấy điểm $M$, trên tia đối của tia $CB$ lấy điểm $N$ sao cho $BM = CN = %s\\text{ cm}$. '
            'Kẻ $BH \\perp AM$ tại $H$ và $CK \\perp AN$ tại $K$.\\\\*\n'
            'a) Chứng minh rằng $\\triangle ABM = \\triangle ACN$, từ đó suy ra tam giác $AMN$ cân tại $A$.\\\\*\n'
            'b) Gọi $O$ là giao điểm của hai đường thẳng $BH$ và $CK$. Chứng minh rằng điểm $O$ nằm trên đường trung trực của đoạn thẳng $BC$.\n%s'
        ) % (ab, bc, bm, tikz_hinh)

        loigiai = (
            '%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $\\triangle ABC$ cân tại $A$ nên $AB = AC = %s\\text{ cm}$ và $\\widehat{ABC} = \\widehat{ACB}$.\\\\*\n'
            'Vì $\\widehat{ABM}$ kề bù với $\\widehat{ABC}$ và $\\widehat{ACN}$ kề bù với $\\widehat{ACB}$ nên $\\widehat{ABM} = \\widehat{ACN}$.\\\\*\n'
            'Xét $\\triangle ABM$ và $\\triangle ACN$ có:\\\\*\n'
            '- $AB = AC$ (chứng minh trên);\\\\*\n'
            '- $\\widehat{ABM} = \\widehat{ACN}$ (chứng minh trên);\\\\*\n'
            '- $BM = CN = %s\\text{ cm}$ (theo giả thiết).\\\\*\n'
            'Vậy $\\triangle ABM = \\triangle ACN$ (c.g.c).\\\\*\n'
            'Suy ra $AM = AN$ (hai cạnh tương ứng) và $\\widehat{AMB} = \\widehat{ANC}$ (hai góc tương ứng).\\\\*\n'
            'Do $AM = AN$ nên tam giác $AMN$ cân tại $A$.\n'
            '\\item Xét hai tam giác vuông $BHM$ (vuông tại $H$) và $CKN$ (vuông tại $K$) có:\\\\*\n'
            '- $BM = CN$ (theo giả thiết);\\\\*\n'
            '- $\\widehat{HMB} = \\widehat{KNC}$ (do $\\widehat{AMB} = \\widehat{ANC}$).\\\\*\n'
            'Vậy $\\triangle BHM = \\triangle CKN$ (cạnh huyền - góc nhọn), suy ra $\\widehat{HBM} = \\widehat{KCN}$.\\\\*\n'
            'Ta lại có $\\widehat{OBC} = \\widehat{HBM}$ (hai góc đối đỉnh) và $\\widehat{OCB} = \\widehat{KCN}$ (hai góc đối đỉnh).\\\\*\n'
            'Suy ra $\\widehat{OBC} = \\widehat{OCB}$, do đó tam giác $OBC$ cân tại $O$, tức là $OB = OC$.\\\\*\n'
            'Vì $O$ cách đều hai mút $B$ và $C$ nên điểm $O$ nằm trên đường trung trực của đoạn thẳng $BC$.\n'
            '\\end{enumEX}'
        ) % (bang_tom_tat, ab, bm)

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
