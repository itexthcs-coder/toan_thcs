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

def bt_dang3_p4_b5_c4_hh7(self):
    # Dạng 3: Dựng thêm đoạn thẳng trên tia đối để tạo thành tam giác cân kép
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        goc_c = random.choice([25, 30, 32, 35, 38, 40])
        goc_b = 2 * goc_c
        ab = random.randint(4, 8)
        bc = random.randint(5, 10)
        ad = ab + bc

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (4.5,0);\n'
            '\\coordinate (A) at (1.5,2.2);\n'
            '\\coordinate (D) at (-1.5,-2.2);\n'
            '\\draw[line width=1pt] (D)--(A)--(C)--(B)--cycle (B)--(A);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Tam giác} & \\textbf{Tính chất / Góc} & \\textbf{Kết quả suy ra} \\\\ \\hline\n'
            '$\\triangle BCD$ & $BD = BC = %s\\text{ cm}$, góc ngoài $\\widehat{ABC} = %s^\\circ$ & $\\triangle BCD$ cân tại $B$, $\\widehat{BDC} = \\widehat{BCD} = %s^\\circ$ \\\\ \\hline\n'
            '$\\triangle ACD$ & $\\widehat{ADC} = \\widehat{ACD} = %s^\\circ$ & $\\triangle ACD$ cân tại $A \\Rightarrow AC = AD = %s\\text{ cm}$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (bc, goc_b, goc_c, goc_c, ad)

        noidungcauhoi = (
            'Cho tam giác $ABC$ có $\\widehat{C} = %s^\\circ$, $\\widehat{B} = 2\\widehat{C}$, $AB = %s\\text{ cm}$ và $BC = %s\\text{ cm}$. '
            'Trên tia đối của tia $BA$ lấy điểm $D$ sao cho $BD = BC$.\\\\*\n'
            'a) Chứng minh rằng tam giác $BCD$ cân tại $B$ và tính số đo góc $BDC$.\\\\*\n'
            'b) Chứng minh rằng tam giác $ACD$ cân tại $A$, từ đó tính độ dài cạnh $AC$.\n%s'
        ) % (goc_c, ab, bc, tikz_hinh)

        loigiai = (
            '%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Xét $\\triangle BCD$ có $BD = BC$ (theo giả thiết) nên tam giác $BCD$ cân tại $B$.\\\\*\n'
            'Suy ra hai góc ở đáy bằng nhau: $\\widehat{BDC} = \\widehat{BCD}$.\\\\*\n'
            'Mặt khác, $\\widehat{ABC}$ là góc ngoài tại đỉnh $B$ của $\\triangle BCD$ nên:\\\\*\n'
            '$\\widehat{ABC} = \\widehat{BDC} + \\widehat{BCD} = 2\\widehat{BDC}$.\\\\*\n'
            'Theo giả thiết, $\\widehat{ABC} = 2\\widehat{ACB} = 2 \\cdot %s^\\circ = %s^\\circ$.\\\\*\n'
            'Do đó $2\\widehat{BDC} = %s^\\circ \\Rightarrow \\widehat{BDC} = %s^\\circ$.\n'
            '\\item Vì tia $BC$ nằm giữa hai tia $BA$ và $BD$ (do $D$ thuộc tia đối của tia $BA$) nên:\\\\*\n'
            '$\\widehat{ACD} = \\widehat{ACB} + \\widehat{BCD} = %s^\\circ + %s^\\circ = %s^\\circ$.\\\\*\n'
            'Xét $\\triangle ACD$ có $\\widehat{ADC} = \\widehat{BDC} = %s^\\circ$ và $\\widehat{ACD} = %s^\\circ$.\\\\*\n'
            'Suy ra $\\widehat{ADC} = \\widehat{ACD}$, do đó tam giác $ACD$ cân tại $A$.\\\\*\n'
            'Vì $\\triangle ACD$ cân tại $A$ nên $AC = AD$.\\\\*\n'
            'Vì điểm $B$ nằm giữa hai điểm $A$ và $D$ nên $AD = AB + BD = AB + BC = %s + %s = %s\\text{ cm}$.\\\\*\n'
            'Vậy $AC = %s\\text{ cm}$.\n'
            '\\end{enumEX}'
        ) % (
            bang_tom_tat,
            goc_c, goc_b, goc_b, goc_c,
            goc_c, goc_c, goc_b,
            goc_c, goc_b,
            ab, bc, ad, ad
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
