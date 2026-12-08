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

def bt_dang4_p4_b5_c4_hh7(self):
    # Dạng 4: Giao điểm của đường trung trực cạnh bên với cạnh bên còn lại
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        bc = random.randint(4, 12)
        ab = bc + random.randint(3, 7)

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (2.8,0);\n'
            '\\coordinate (A) at (1.4,4.3);\n'
            '\\coordinate (M) at (2.1,2.15);\n'
            '\\coordinate (D) at (0.86,2.65);\n'
            '\\coordinate (d1) at (3.2,1.79);\n'
            '\\coordinate (d2) at (0.1,2.9);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (C)--(D) (d1)--(d2);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[left] {$D$};\n'
            '\\fill (M) circle (1pt) node[above right] {$M$};\n'
            '\\node[above] at (d2) {$d$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Tam giác} & \\textbf{Cơ sở suy luận} & \\textbf{Các góc} \\\\ \\hline\n'
            '$\\triangle ABC$ & Cân tại $A$, $\\widehat{A} = 36^\\circ$ & $\\widehat{B} = \\widehat{ACB} = 72^\\circ$ \\\\ \\hline\n'
            '$\\triangle ACD$ & $D$ thuộc trung trực $AC \\Rightarrow DA = DC$ & $\\widehat{ACD} = \\widehat{A} = 36^\\circ$, $\\widehat{ADC} = 108^\\circ$ \\\\ \\hline\n'
            '$\\triangle BCD$ & $\\widehat{BDC} = 180^\\circ - 108^\\circ = 72^\\circ = \\widehat{B}$ & Cân tại $C$, $\\widehat{BCD} = 36^\\circ$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác $ABC$ cân tại $A$ có $\\widehat{A} = 36^\\circ$, cạnh bên $AB = %s\\text{ cm}$ và cạnh đáy $BC = %s\\text{ cm}$. '
            'Đường trung trực $d$ của cạnh $AC$ cắt cạnh $AC$ tại $M$ và cắt cạnh $AB$ tại $D$.\\\\*\n'
            'a) Chứng minh rằng tam giác $ACD$ và tam giác $BCD$ là các tam giác cân.\\\\*\n'
            'b) Tính số đo các góc của tam giác $BCD$ và tính độ dài đoạn thẳng $AD$.\n%s'
        ) % (ab, bc, tikz_hinh)

        loigiai = (
            '%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $D$ nằm trên đường trung trực $d$ của đoạn thẳng $AC$ nên $D$ cách đều hai mút $A$ và $C$, tức là $DA = DC$.\\\\*\n'
            'Suy ra tam giác $ACD$ cân tại $D$.\\\\*\n'
            'Do $\\triangle ACD$ cân tại $D$ nên $\\widehat{ACD} = \\widehat{DAC} = 36^\\circ$.\\\\*\n'
            'Mặt khác, tam giác $ABC$ cân tại $A$ có $\\widehat{A} = 36^\\circ$ nên:\\\\*\n'
            '$\\widehat{ABC} = \\widehat{ACB} = \\frac{180^\\circ - 36^\\circ}{2} = 72^\\circ$.\\\\*\n'
            'Xét $\\triangle ACD$ có $\\widehat{BDC}$ là góc ngoài tại đỉnh $D$ nên:\\\\*\n'
            '$\\widehat{BDC} = \\widehat{DAC} + \\widehat{ACD} = 36^\\circ + 36^\\circ = 72^\\circ$.\\\\*\n'
            'Xét $\\triangle BCD$ có $\\widehat{CBD} = \\widehat{BDC} = 72^\\circ$, suy ra tam giác $BCD$ cân tại $C$.\n'
            '\\item Trong $\\triangle BCD$ cân tại $C$, ta có: $\\widehat{CBD} = 72^\\circ$, $\\widehat{BDC} = 72^\\circ$ và:\\\\*\n'
            '$\\widehat{BCD} = 180^\\circ - (72^\\circ + 72^\\circ) = 36^\\circ$.\\\\*\n'
            'Vì $\\triangle BCD$ cân tại $C$ nên $CD = BC = %s\\text{ cm}$.\\\\*\n'
            'Mà $DA = DC$ (chứng minh trên) nên $AD = %s\\text{ cm}$.\n'
            '\\end{enumEX}'
        ) % (bang_tom_tat, bc, bc)

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
