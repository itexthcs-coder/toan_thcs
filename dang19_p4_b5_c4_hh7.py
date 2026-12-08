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

def bt_dang19_p4_b5_c4_hh7(self):
    # Dạng 19 (Ứng dụng thực tế): Đo đạc khoảng cách gián tiếp qua chướng ngại vật (hồ nước)
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        ad = random.randint(35, 85)

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (C) at (0,0);\n'
            '\\coordinate (A) at (1.5,2.6);\n'
            '\\coordinate (B) at (3.0,0);\n'
            '\\coordinate (D) at (-1.5,2.6);\n'
            '\\draw[line width=1pt] (A)--(C)--(D)--cycle (C)--(B);\n'
            '\\draw[line width=1pt, dashed] (A)--(B);\n'
            '\\fill (A) circle (1pt) node[above right] {$A$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\fill (D) circle (1pt) node[above left] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Tam giác} & \\textbf{Dữ kiện đo đạc} & \\textbf{Kết luận} \\\\ \\hline\n'
            '$\\triangle ACD$ (trên bờ) & $\\widehat{ACD} = 60^\\circ$, $\\widehat{ADC} = 60^\\circ$, $AD = %s\\text{ m}$ & $\\triangle ACD$ đều $\\Rightarrow AC = CD = %s\\text{ m}$ \\\\ \\hline\n'
            '$\\triangle ABC$ (qua hồ) & $CB = CD = %s\\text{ m} = AC$, $\\widehat{ACB} = 60^\\circ$ & $\\triangle ABC$ đều $\\Rightarrow AB = %s\\text{ m}$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (ad, ad, ad, ad)

        noidungcauhoi = (
            'Để đo chiều rộng $AB$ của một hồ nước mà không thể đi trực tiếp qua mặt hồ, một nhóm học sinh đứng trên bãi đất phẳng một bên bờ hồ và thực hiện như sau: '
            'Chọn điểm $C$ trên bờ sao cho góc $\\widehat{ACB} = 60^\\circ$. Trên nửa mặt phẳng bờ $AC$ không chứa điểm $B$, các bạn kẻ tia $Cx$ tạo với $CA$ một góc $\\widehat{ACx} = 60^\\circ$, '
            'sau đó đóng một chiếc cọc tại điểm $D$ thuộc tia $Cx$ sao cho $CD = CB$, rồi đo được góc $\\widehat{ADC} = 60^\\circ$ và khoảng cách $AD = %s\\text{ m}$.\\\\*\n'
            'a) Chứng minh rằng tam giác $ACD$ là tam giác đều, từ đó suy ra tam giác $ABC$ cân tại $C$.\\\\*\n'
            'b) Giải thích tại sao từ các số liệu trên có thể khẳng định chiều rộng $AB$ của hồ nước đúng bằng $%s\\text{ m}$.\n%s'
        ) % (ad, ad, tikz_hinh)

        loigiai = (
            '%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Xét $\\triangle ACD$ có $\\widehat{ACD} = 60^\\circ$ và $\\widehat{ADC} = 60^\\circ$.\\\\*\n'
            'Theo định lí tổng ba góc trong một tam giác, ta có:\\\\*\n'
            '$\\widehat{CAD} = 180^\\circ - (\\widehat{ACD} + \\widehat{ADC}) = 180^\\circ - (60^\\circ + 60^\\circ) = 60^\\circ$.\\\\*\n'
            'Vì tam giác $ACD$ có ba góc bằng nhau (cùng bằng $60^\\circ$) nên tam giác $ACD$ là tam giác đều.\\\\*\n'
            'Suy ra $AC = CD = AD = %s\\text{ m}$.\\\\*\n'
            'Mặt khác, theo cách dựng thì $CB = CD$, do đó $AC = CB = %s\\text{ m}$.\\\\*\n'
            'Vậy tam giác $ABC$ cân tại $C$.\n'
            '\\item Xét tam giác $ABC$ cân tại $C$ (chứng minh trên) lại có $\\widehat{ACB} = 60^\\circ$ nên tam giác $ABC$ là tam giác đều.\\\\*\n'
            'Do đó ba cạnh của tam giác $ABC$ bằng nhau: $AB = AC = BC = %s\\text{ m}$.\\\\*\n'
            'Vậy chiều rộng $AB$ của hồ nước đúng bằng $%s\\text{ m}$.\n'
            '\\end{enumEX}'
        ) % (bang_tom_tat, ad, ad, ad, ad)

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
