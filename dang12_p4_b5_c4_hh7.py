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

def bt_dang12_p4_b5_c4_hh7(self):
    # Dạng 12: Đường trung trực của cạnh đáy cắt đường cao kẻ từ đỉnh đáy
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        goc_a = random.choice([40, 44, 48, 50, 52, 56, 60, 64])
        goc_day = (180 - goc_a) // 2
        goc_abh = 90 - goc_a
        goc_hbc = goc_day - goc_abh
        kc = random.randint(4, 11)

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (3.6,0);\n'
            '\\coordinate (A) at (1.8,3.8);\n'
            '\\coordinate (M) at (1.8,0);\n'
            '\\coordinate (H) at (2.38,2.57);\n'
            '\\coordinate (K) at (1.8,1.94);\n'
            '\\coordinate (D) at (2.82,1.65);\n'
            '\\coordinate (d1) at (1.8,-0.6);\n'
            '\\coordinate (d2) at (1.8,4.3);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(H) (K)--(C) (d1)--(d2);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (H) circle (1pt) node[above right] {$H$};\n'
            '\\fill (K) circle (1pt) node[below left] {$K$};\n'
            '\\fill (D) circle (1pt) node[right] {$D$};\n'
            '\\node[right] at (d2) {$d$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Đại lượng} & \\textbf{Công thức tính} & \\textbf{Giá trị} \\\\ \\hline\n'
            '$\\widehat{ABC} = \\widehat{ACB}$ & $\\frac{180^\\circ - %s^\\circ}{2}$ & $%s^\\circ$ \\\\ \\hline\n'
            '$\\widehat{ABH}$ & $90^\\circ - \\widehat{A}$ (trong $\\triangle ABH$ vuông tại $H$) & $%s^\\circ$ \\\\ \\hline\n'
            '$\\widehat{KBC} = \\widehat{KCB}$ & $\\widehat{ABC} - \\widehat{ABH}$ & $%s^\\circ$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (goc_a, goc_day, goc_abh, goc_hbc)

        noidungcauhoi = (
            'Cho tam giác $ABC$ cân tại $A$ có $\\widehat{A} = %s^\\circ$. Kẻ đường cao $BH$ ($H \\in AC$). '
            'Đường trung trực $d$ của đoạn thẳng $BC$ cắt đường thẳng $BH$ tại $K$ và cắt cạnh $AC$ tại $D$.\\\\*\n'
            'a) Chứng minh rằng tam giác $KBC$ cân tại $K$ và tính độ dài đoạn thẳng $KB$ biết $KC = %s\\text{ cm}$.\\\\*\n'
            'b) Tính số đo $\\widehat{ABH}$, $\\widehat{KBC}$ và chứng minh rằng $\\widehat{KCB} = \\widehat{ABH}$.\n%s'
        ) % (goc_a, kc, tikz_hinh)

        loigiai = (
            '%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì điểm $K$ nằm trên đường trung trực $d$ của đoạn thẳng $BC$ nên $KB = KC$.\\\\*\n'
            'Suy ra tam giác $KBC$ cân tại $K$.\\\\*\n'
            'Vì $KC = %s\\text{ cm}$ nên $KB = %s\\text{ cm}$.\n'
            '\\item Trong tam giác vuông $ABH$ (vuông tại $H$), hai góc nhọn phụ nhau nên:\\\\*\n'
            '$\\widehat{ABH} = 90^\\circ - \\widehat{A} = 90^\\circ - %s^\\circ = %s^\\circ$.\\\\*\n'
            'Vì tam giác $ABC$ cân tại $A$ nên hai góc ở đáy bằng nhau:\\\\*\n'
            '$\\widehat{ABC} = \\widehat{ACB} = \\frac{180^\\circ - \\widehat{A}}{2} = \\frac{180^\\circ - %s^\\circ}{2} = %s^\\circ$.\\\\*\n'
            'Vì tia $BH$ nằm giữa hai tia $BA$ và $BC$ (do $\\widehat{A} = %s^\\circ < 90^\\circ$) nên:\\\\*\n'
            '$\\widehat{KBC} = \\widehat{ABC} - \\widehat{ABH} = %s^\\circ - %s^\\circ = %s^\\circ$.\\\\*\n'
            'Vì $\\triangle KBC$ cân tại $K$ nên $\\widehat{KCB} = \\widehat{KBC} = %s^\\circ$.\\\\*\n'
            'So sánh kết quả, ta thấy $\\widehat{KCB} = \\widehat{ABH} = %s^\\circ$.\n'
            '\\end{enumEX}'
        ) % (
            bang_tom_tat,
            kc, kc,
            goc_a, goc_abh,
            goc_a, goc_day,
            goc_a, goc_day, goc_abh, goc_hbc,
            goc_hbc, goc_abh
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
