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

def bt_dang7_p4_b5_c4_hh7(self):
    # Dạng 7: Tam giác vuông cân và đường thẳng qua đỉnh góc vuông
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        bh = random.randint(2, 7)
        ck = random.randint(3, 9)
        hk = bh + ck

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (2.2,0);\n'
            '\\coordinate (H) at (0,0);\n'
            '\\coordinate (K) at (4.8,0);\n'
            '\\coordinate (x) at (-0.8,0);\n'
            '\\coordinate (y) at (5.6,0);\n'
            '\\coordinate (B) at (0,2.6);\n'
            '\\coordinate (C) at (4.8,2.2);\n'
            '\\draw[line width=1pt] (x)--(y) (B)--(A)--(C)--cycle (B)--(H) (C)--(K);\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (K) circle (1pt) node[below] {$K$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[above right] {$C$};\n'
            '\\node[left] at (x) {$x$};\n'
            '\\node[right] at (y) {$y$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Cặp yếu tố} & \\textbf{Giá trị / Quan hệ} & \\textbf{Lí do} \\\\ \\hline\n'
            '$\\widehat{AHB}$ và $\\widehat{CKA}$ & Cùng bằng $90^\\circ$ & $BH \\perp xy$ tại $H$, $CK \\perp xy$ tại $K$ \\\\ \\hline\n'
            '$AB$ và $CA$ & $AB = CA$ & $\\triangle ABC$ vuông cân tại $A$ \\\\ \\hline\n'
            '$\\widehat{ABH}$ và $\\widehat{CAK}$ & Cùng phụ với $\\widehat{BAH}$ & $\\widehat{BAH} + \\widehat{CAK} = 90^\\circ$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác $ABC$ vuông cân tại $A$. Qua $A$ kẻ đường thẳng $xy$ bất kì không cắt đoạn thẳng $BC$. '
            'Kẻ $BH$ và $CK$ cùng vuông góc với đường thẳng $xy$ ($H, K \\in xy$).\\\\*\n'
            'a) Chứng minh rằng $\\triangle AHB = \\triangle CKA$.\\\\*\n'
            'b) Biết $BH = %s\\text{ cm}$ và $CK = %s\\text{ cm}$, hãy chứng minh $HK = BH + CK$ và tính độ dài đoạn thẳng $HK$.\n%s'
        ) % (bh, ck, tikz_hinh)

        loigiai = (
            '%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $BH \\perp xy$ tại $H$ và $CK \\perp xy$ tại $K$ nên $\\widehat{AHB} = \\widehat{CKA} = 90^\\circ$.\\\\*\n'
            'Trong tam giác vuông $AHB$, hai góc nhọn phụ nhau nên: $\\widehat{BAH} + \\widehat{ABH} = 90^\\circ$.\\\\*\n'
            'Mặt khác, vì $xy$ không cắt đoạn thẳng $BC$ nên tia $AB$ nằm giữa hai tia $AH$ và $AC$, suy ra:\\\\*\n'
            '$\\widehat{BAH} + \\widehat{BAC} + \\widehat{CAK} = 180^\\circ$.\\\\*\n'
            'Vì $\\triangle ABC$ vuông cân tại $A$ nên $\\widehat{BAC} = 90^\\circ$ và $AB = AC$.\\\\*\n'
            'Do đó $\\widehat{BAH} + \\widehat{CAK} = 180^\\circ - 90^\\circ = 90^\\circ$.\\\\*\n'
            'Suy ra $\\widehat{ABH} = \\widehat{CAK}$ (cùng phụ với $\\widehat{BAH}$).\\\\*\n'
            'Xét hai tam giác vuông $AHB$ và $CKA$ có:\\\\*\n'
            '- $AB = CA$ (chứng minh trên);\\\\*\n'
            '- $\\widehat{ABH} = \\widehat{CAK}$ (chứng minh trên).\\\\*\n'
            'Vậy $\\triangle AHB = \\triangle CKA$ (cạnh huyền - góc nhọn).\n'
            '\\item Vì $\\triangle AHB = \\triangle CKA$ nên $AH = CK$ và $HB = KA$ (các cạnh tương ứng).\\\\*\n'
            'Do điểm $A$ nằm giữa hai điểm $H$ và $K$ nên:\\\\*\n'
            '$HK = HA + AK = CK + BH = BH + CK$.\\\\*\n'
            'Thay số $BH = %s\\text{ cm}$ và $CK = %s\\text{ cm}$, ta được: $HK = %s + %s = %s\\text{ cm}$.\n'
            '\\end{enumEX}'
        ) % (bang_tom_tat, bh, ck, bh, ck, hk)

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
