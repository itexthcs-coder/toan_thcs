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

def bt_dang5_p4_b5_c4_hh7(self):
    # Dạng 5: Hai tam giác đều dựng ra phía ngoài trên hai cạnh của một tam giác bất kì
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        goc_bac = random.choice([40, 45, 50, 55, 65, 70, 75, 80])
        goc_tong = 60 + goc_bac
        be = random.randint(6, 14)

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (3.6,0);\n'
            '\\coordinate (A) at (1.3,2.3);\n'
            '\\coordinate (D) at (-1.34,2.27);\n'
            '\\coordinate (E) at (4.44,2.27);\n'
            '\\coordinate (M) at (1.69,0.86);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D)--(B) (A)--(E)--(C) (B)--(E) (C)--(D);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[left] {$D$};\n'
            '\\fill (E) circle (1pt) node[right] {$E$};\n'
            '\\fill (M) circle (1pt) node[below] {$M$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Đối tượng} & \\textbf{Tính chất tam giác đều} & \\textbf{Hệ quả sử dụng} \\\\ \\hline\n'
            '$\\triangle ABD$ đều & $AB = AD$, $\\widehat{DAB} = 60^\\circ$ & $\\widehat{DAC} = 60^\\circ + \\widehat{BAC} = %s^\\circ$ \\\\ \\hline\n'
            '$\\triangle ACE$ đều & $AE = AC$, $\\widehat{EAC} = 60^\\circ$ & $\\widehat{BAE} = 60^\\circ + \\widehat{BAC} = %s^\\circ$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (goc_tong, goc_tong)

        noidungcauhoi = (
            'Cho tam giác $ABC$ nhọn có $\\widehat{BAC} = %s^\\circ$. Vẽ ra phía ngoài tam giác $ABC$ hai tam giác đều $ABD$ và $ACE$. '
            'Gọi $M$ là giao điểm của $BE$ và $CD$.\\\\*\n'
            'a) Chứng minh rằng $\\triangle ABE = \\triangle ADC$, từ đó suy ra độ dài đoạn thẳng $CD$ biết $BE = %s\\text{ cm}$.\\\\*\n'
            'b) Tính số đo góc $BMC$.\n%s'
        ) % (goc_bac, be, tikz_hinh)

        loigiai = (
            '%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $\\triangle ABD$ đều nên $AB = AD$ và $\\widehat{DAB} = 60^\\circ$.\\\\*\n'
            'Vì $\\triangle ACE$ đều nên $AE = AC$ và $\\widehat{EAC} = 60^\\circ$.\\\\*\n'
            'Ta có:\\\\*\n'
            '$\\widehat{BAE} = \\widehat{BAC} + \\widehat{EAC} = %s^\\circ + 60^\\circ = %s^\\circ$;\\\\*\n'
            '$\\widehat{DAC} = \\widehat{BAC} + \\widehat{DAB} = %s^\\circ + 60^\\circ = %s^\\circ$.\\\\*\n'
            'Suy ra $\\widehat{BAE} = \\widehat{DAC} = %s^\\circ$.\\\\*\n'
            'Xét $\\triangle ABE$ và $\\triangle ADC$ có:\\\\*\n'
            '- $AB = AD$ (chứng minh trên);\\\\*\n'
            '- $\\widehat{BAE} = \\widehat{DAC}$ (chứng minh trên);\\\\*\n'
            '- $AE = AC$ (chứng minh trên).\\\\*\n'
            'Vậy $\\triangle ABE = \\triangle ADC$ (c.g.c).\\\\*\n'
            'Suy ra $CD = BE = %s\\text{ cm}$ (hai cạnh tương ứng).\n'
            '\\item Vì $\\triangle ABE = \\triangle ADC$ nên $\\widehat{ABE} = \\widehat{ADC}$ (hai góc tương ứng).\\\\*\n'
            'Gọi $N$ là giao điểm của $AB$ và $CD$. Trong $\\triangle ADN$ và $\\triangle MBN$ có:\\\\*\n'
            '$\\widehat{ADN} = \\widehat{MBN}$ (chứng minh trên) và $\\widehat{AND} = \\widehat{MNB}$ (hai góc đối đỉnh).\\\\*\n'
            'Do tổng ba góc trong mỗi tam giác bằng $180^\\circ$ nên suy ra $\\widehat{BMN} = \\widehat{DAN} = 60^\\circ$.\\\\*\n'
            'Vì $\\widehat{BMC}$ và $\\widehat{BMN}$ là hai góc kề bù nên:\\\\*\n'
            '$\\widehat{BMC} = 180^\\circ - \\widehat{BMN} = 180^\\circ - 60^\\circ = 120^\\circ$.\n'
            '\\end{enumEX}'
        ) % (
            bang_tom_tat,
            goc_bac, goc_tong, goc_bac, goc_tong, goc_tong,
            be
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
