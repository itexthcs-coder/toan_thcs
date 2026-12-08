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

def bt_dang20_p4_b5_c4_hh7(self):
    # Dạng 20 (Ứng dụng thực tế): Thiết kế cánh diều hình tứ giác đối xứng (Cánh diều Delta)
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        goc_dau = random.choice([80, 90, 100, 110])
        goc_duoi = random.choice([40, 50, 60, 70])
        goc_canh = (360 - goc_dau - goc_duoi) // 2
        bd = random.choice([40, 50, 60, 70, 80])
        goc_abd = (180 - goc_dau) // 2
        goc_cbd = (180 - goc_duoi) // 2

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (B) at (-2.0,0);\n'
            '\\coordinate (D) at (2.0,0);\n'
            '\\coordinate (A) at (0,1.6);\n'
            '\\coordinate (C) at (0,-3.2);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C) (B)--(D);\n'
            '\\fill (O) circle (1pt) node[below left] {$O$};\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\fill (D) circle (1pt) node[right] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Bộ phận khung diều} & \\textbf{Tính chất hình học} & \\textbf{Kết quả đạt được} \\\\ \\hline\n'
            'Thanh dọc $AC$ và thanh ngang $BD$ & Vuông góc tại trung điểm $O$ của $BD$ & $AC$ là đường trung trực của $BD$ \\\\ \\hline\n'
            'Hai mép đầu diều $AB, AD$ & $A$ thuộc trung trực $BD$, $\\widehat{BAD} = %s^\\circ$ & $AB = AD$, $\\widehat{ABD} = %s^\\circ$ \\\\ \\hline\n'
            'Hai mép đuôi diều $CB, CD$ & $C$ thuộc trung trực $BD$, $\\widehat{BCD} = %s^\\circ$ & $CB = CD$, $\\widehat{CBD} = %s^\\circ$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (goc_dau, goc_abd, goc_duoi, goc_cbd)

        noidungcauhoi = (
            'Một nghệ nhân làm diều tạo khung cho một chiếc diều bằng hai thanh tre thẳng $AC$ và $BD$ buộc vuông góc với nhau tại điểm $O$ sao cho $O$ là trung điểm của thanh ngang $BD = %s\\text{ cm}$ (với $OA < OC$). '
            'Sau đó nghệ nhân căng giấy phủ kín bốn cạnh $AB, BC, CD, DA$.\\\\*\n'
            'a) Chứng minh rằng thanh dọc $AC$ là đường trung trực của thanh ngang $BD$, từ đó giải thích vì sao hai cánh bên trái và bên phải của diều hoàn toàn bằng nhau ($\\triangle ABC = \\triangle ADC$).\\\\*\n'
            'b) Biết phần đầu diều tạo góc $\\widehat{BAD} = %s^\\circ$ và phần đuôi diều tạo góc $\\widehat{BCD} = %s^\\circ$. Tính số đo góc $\\widehat{ABC}$ ở mỗi bên cánh diều.\n%s'
        ) % (bd, goc_dau, goc_duoi, tikz_hinh)

        loigiai = (
            '%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì hai thanh tre $AC$ và $BD$ vuông góc với nhau tại trung điểm $O$ của $BD$ nên theo định nghĩa, đường thẳng $AC$ là đường trung trực của đoạn thẳng $BD$.\\\\*\n'
            'Vì điểm $A$ và điểm $C$ cùng nằm trên đường trung trực $AC$ của đoạn thẳng $BD$ nên $AB = AD$ và $CB = CD$.\\\\*\n'
            'Xét $\\triangle ABC$ và $\\triangle ADC$ có:\\\\*\n'
            '- $AB = AD$ (chứng minh trên);\\\\*\n'
            '- $CB = CD$ (chứng minh trên);\\\\*\n'
            '- $AC$ là cạnh chung.\\\\*\n'
            'Vậy $\\triangle ABC = \\triangle ADC$ (c.c.c), do đó hai cánh bên trái và bên phải của diều có hình dạng và kích thước hoàn toàn bằng nhau.\n'
            '\\item Vì $AB = AD$ nên tam giác $ABD$ cân tại $A$, suy ra hai góc ở đáy bằng nhau:\\\\*\n'
            '$\\widehat{ABD} = \\widehat{ADB} = \\frac{180^\\circ - \\widehat{BAD}}{2} = \\frac{180^\\circ - %s^\\circ}{2} = %s^\\circ$.\\\\*\n'
            'Vì $CB = CD$ nên tam giác $CBD$ cân tại $C$, suy ra hai góc ở đáy bằng nhau:\\\\*\n'
            '$\\widehat{CBD} = \\widehat{CDB} = \\frac{180^\\circ - \\widehat{BCD}}{2} = \\frac{180^\\circ - %s^\\circ}{2} = %s^\\circ$.\\\\*\n'
            'Vì tia $BD$ nằm giữa hai tia $BA$ và $BC$ nên:\\\\*\n'
            '$\\widehat{ABC} = \\widehat{ABD} + \\widehat{CBD} = %s^\\circ + %s^\\circ = %s^\\circ$.\n'
            '\\end{enumEX}'
        ) % (
            bang_tom_tat,
            goc_dau, goc_abd,
            goc_duoi, goc_cbd,
            goc_abd, goc_cbd, goc_canh
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
