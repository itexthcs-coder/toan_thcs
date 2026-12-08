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

def bt_dang17_p4_b5_c4_hh7(self):
    # Dạng 17 (Ứng dụng thực tế): Thiết kế kết cấu giàn vì kèo mái nhà chữ A chịu lực
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        bc = random.choice([6, 8, 10, 12])
        bh = bc // 2
        goc_b = random.choice([25, 30, 35, 40])
        goc_a = 180 - 2 * goc_b
        goc_bah = 90 - goc_b
        goc_mhn = 180 - goc_a

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (-2.8,0);\n'
            '\\coordinate (C) at (2.8,0);\n'
            '\\coordinate (H) at (0,0);\n'
            '\\coordinate (A) at (0,1.8);\n'
            '\\coordinate (M) at (-0.82,1.27);\n'
            '\\coordinate (N) at (0.82,1.27);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H) (H)--(M) (H)--(N);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (M) circle (1pt) node[above left] {$M$};\n'
            '\\fill (N) circle (1pt) node[above right] {$N$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Bộ phận vì kèo} & \\textbf{Yếu tố hình học} & \\textbf{Thông số kỹ thuật} \\\\ \\hline\n'
            'Thanh ngang $BC$ & Nhịp mái, $H$ là trung điểm $BC$ & $BC = %s\\text{ m}$, $HB = HC = %s\\text{ m}$ \\\\ \\hline\n'
            'Hai mái $AB, AC$ & $\\triangle ABC$ cân tại $A$, $\\widehat{B} = \\widehat{C} = %s^\\circ$ & $\\widehat{BAC} = %s^\\circ$ \\\\ \\hline\n'
            'Thanh giằng $HM, HN$ & $HM \\perp AB$, $HN \\perp AC$ & $HM = HN$, $\\widehat{MHN} = %s^\\circ$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (bc, bh, goc_b, goc_a, goc_mhn)

        noidungcauhoi = (
            'Một khung kèo mái nhà bằng thép có mặt cắt là tam giác $ABC$ cân tại đỉnh $A$, với nhịp ngang $BC = %s\\text{ m}$ và góc nghiêng của mỗi mái so với phương ngang là $\\widehat{B} = \\widehat{C} = %s^\\circ$. '
            'Để gia cố kết cấu, kĩ sư lắp thêm thanh chống đứng $AH$ nối từ đỉnh $A$ xuống trung điểm $H$ của thanh ngang $BC$, đồng thời lắp hai thanh giằng phụ $HM$ và $HN$ lần lượt vuông góc với hai mái $AB$ và $AC$ ($M \\in AB, N \\in AC$).\\\\*\n'
            'a) Chứng minh rằng thanh chống đứng $AH$ nằm trên đường trung trực của thanh ngang $BC$ và hai thanh giằng phụ $HM, HN$ có độ dài bằng nhau.\\\\*\n'
            'b) Tính số đo góc tạo bởi hai thanh giằng phụ $\\widehat{MHN}$.\n%s'
        ) % (bc, goc_b, tikz_hinh)

        loigiai = (
            '%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì khung kèo $\\triangle ABC$ cân tại $A$ nên $AB = AC$, suy ra điểm $A$ nằm trên đường trung trực của đoạn thẳng $BC$.\\\\*\n'
            'Vì $H$ là trung điểm của $BC$ nên $HB = HC = \\frac{%s}{2} = %s\\text{ m}$, suy ra điểm $H$ cũng nằm trên đường trung trực của đoạn thẳng $BC$.\\\\*\n'
            'Vậy thanh chống đứng $AH$ nằm trên đường trung trực của thanh ngang $BC$ (suy ra $AH \\perp BC$).\\\\*\n'
            'Xét hai tam giác vuông $HMB$ (vuông tại $M$) và $HNC$ (vuông tại $N$) có:\\\\*\n'
            '- $HB = HC$ (chứng minh trên);\\\\*\n'
            '- $\\widehat{B} = \\widehat{C} = %s^\\circ$ (theo giả thiết).\\\\*\n'
            'Vậy $\\triangle HMB = \\triangle HNC$ (cạnh huyền - góc nhọn), suy ra $HM = HN$ (hai cạnh tương ứng).\n'
            '\\item Trong tam giác vuông $AHB$ (vuông tại $H$), hai góc nhọn phụ nhau nên:\\\\*\n'
            '$\\widehat{BAH} = 90^\\circ - \\widehat{B} = 90^\\circ - %s^\\circ = %s^\\circ$.\\\\*\n'
            'Tương tự, $\\widehat{CAH} = 90^\\circ - \\widehat{C} = %s^\\circ$.\\\\*\n'
            'Trong tam giác vuông $AMH$ (vuông tại $M$), ta có: $\\widehat{AHM} = 90^\\circ - \\widehat{MAH} = 90^\\circ - %s^\\circ = %s^\\circ$.\\\\*\n'
            'Trong tam giác vuông $ANH$ (vuông tại $N$), ta có: $\\widehat{AHN} = 90^\\circ - \\widehat{NAH} = 90^\\circ - %s^\\circ = %s^\\circ$.\\\\*\n'
            'Vì tia $HA$ nằm giữa hai tia $HM$ và $HN$ nên:\\\\*\n'
            '$\\widehat{MHN} = \\widehat{AHM} + \\widehat{AHN} = %s^\\circ + %s^\\circ = %s^\\circ$.\n'
            '\\end{enumEX}'
        ) % (
            bang_tom_tat,
            bc, bh, goc_b,
            goc_b, goc_bah, goc_bah,
            goc_bah, goc_b, goc_bah, goc_b,
            goc_b, goc_b, goc_mhn
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
