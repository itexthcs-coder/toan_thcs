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
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

import random
from decimal import Decimal, ROUND_HALF_UP


def fmt_frac(fr):
    if fr.denominator == 1:
        return str(fr.numerator)
    return '\\frac{%s}{%s}' % (fr.numerator, fr.denominator)


def fmt_num(val):
    if isinstance(val, int):
        return str(val)
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        d = Decimal(str(val)).quantize(Decimal('0.0001'), rounding=ROUND_HALF_UP).normalize()
        s = format(d, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    d = Decimal(str(val)).normalize()
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def bt_dang3_p2_b4_c9_hh8(self):
    # Dạng 3: Trường hợp đồng dạng đặc biệt (cạnh huyền - cạnh góc vuông)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        triple = random.choice([(5, 12, 13), (8, 15, 17), (7, 24, 25)])
        a0, b0, c0 = triple
        k = random.choice([2, 3])
        AB = a0
        AC = b0
        BC = c0
        AC1 = b0 * k
        BC1 = c0 * k
        k_sq = k**2

        hinh_ve = (
            '\n\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (0,1.8);\n'
            '\\coordinate (C) at (2.8,0);\n'
            '\\coordinate (A1) at (4.2,0);\n'
            '\\coordinate (B1) at (4.2,2.7);\n'
            '\\coordinate (C1) at (8.4,0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A1)--(B1)--(C1)--cycle;\n'
            '\\draw[line width=1pt] (0,0.22)--(0.22,0.22)--(0.22,0);\n'
            '\\draw[line width=1pt] (4.2,0.22)--(4.42,0.22)--(4.42,0);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (A1) circle (1pt) node[below left] {$A\'$};\n'
            '\\fill (B1) circle (1pt) node[above left] {$B\'$};\n'
            '\\fill (C1) circle (1pt) node[below right] {$C\'$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho $\\triangle ABC$ vuông tại $A$ có $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$ và $\\triangle A'B'C'$ vuông tại $A'$ có $A'C' = %s\\text{ cm}$, $B'C' = %s\\text{ cm}$.%s'''
            % (AB, BC, AC1, BC1, hinh_ve)
        )

        # Ghép cặp (Mệnh đề, Lời giải tương ứng)
        nb_pair_d = (
            '\\True Độ dài cạnh $AC$ bằng $%s\\text{ cm}$' % AC,
            '''Áp dụng định lí Pythagore vào $\\triangle ABC$ vuông tại $A$, ta có: \\\\ $AC^2 = BC^2 - AB^2 = %s^2 - %s^2 = %s - %s = %s$. \\\\ Suy ra $AC = %s\\text{ cm}$.'''
            % (BC, AB, BC**2, AB**2, AC**2, AC)
        )
        nb_pair_s = (
            'Độ dài cạnh $AC$ bằng $%s\\text{ cm}$' % (AC + 1),
            '''Sai. Áp dụng định lí Pythagore vào $\\triangle ABC$ vuông tại $A$, ta có: \\\\ $AC^2 = BC^2 - AB^2 = %s^2 - %s^2 = %s - %s = %s$. \\\\ Suy ra $AC = %s\\text{ cm}$.'''
            % (BC, AB, BC**2, AB**2, AC**2, AC)
        )

        th_pair_d = (
            '\\True $\\triangle A\'B\'C\' \\backsim \\triangle ABC$ theo trường hợp cạnh huyền – cạnh góc vuông',
            '''Xét hai tam giác vuông $\\triangle A'B'C'$ (vuông tại $A'$) và $\\triangle ABC$ (vuông tại $A$), ta có: \\\\ $\\frac{A'C'}{AC} = \\frac{%s}{%s} = %s$ và $\\frac{B'C'}{BC} = \\frac{%s}{%s} = %s$. \\\\ Suy ra $\\frac{A'C'}{AC} = \\frac{B'C'}{BC} = %s$, nên $\\triangle A'B'C' \\backsim \\triangle ABC$ (cạnh huyền – cạnh góc vuông).'''
            % (AC1, AC, k, BC1, BC, k, k)
        )
        th_pair_s = (
            '$\\triangle A\'B\'C\'$ không đồng dạng với $\\triangle ABC$',
            '''Sai. Xét hai tam giác vuông $\\triangle A'B'C'$ (vuông tại $A'$) và $\\triangle ABC$ (vuông tại $A$), ta có: \\\\ $\\frac{A'C'}{AC} = \\frac{%s}{%s} = %s$ và $\\frac{B'C'}{BC} = \\frac{%s}{%s} = %s$. \\\\ Suy ra $\\frac{A'C'}{AC} = \\frac{B'C'}{BC} = %s$, nên $\\triangle A'B'C' \\backsim \\triangle ABC$ (cạnh huyền – cạnh góc vuông).'''
            % (AC1, AC, k, BC1, BC, k, k)
        )

        vd_pair_d = (
            '\\True $\\widehat{B} = \\widehat{B\'}$',
            '''Vì $\\triangle A'B'C' \\backsim \\triangle ABC$ nên hai góc nhọn tương ứng bằng nhau: $\\widehat{B'} = \\widehat{B}$.'''
        )
        vd_pair_s = (
            '$\\widehat{B} + \\widehat{B\'} = 90^\\circ$',
            '''Sai. Vì $\\triangle A'B'C' \\backsim \\triangle ABC$ nên hai góc nhọn tương ứng bằng nhau: $\\widehat{B'} = \\widehat{B}$ (không thể khẳng định tổng của chúng bằng $90^\\circ$).'''
        )

        vdc_pair_d = (
            '\\True Diện tích $\\triangle A\'B\'C\'$ gấp $%s$ lần diện tích $\\triangle ABC$' % k_sq,
            '''Vì $\\triangle A'B'C' \\backsim \\triangle ABC$ theo tỉ số đồng dạng $k = %s$ nên tỉ số diện tích bằng $k^2 = %s^2 = %s$. \\\\ Vậy diện tích $\\triangle A'B'C'$ gấp $%s$ lần diện tích $\\triangle ABC$.'''
            % (k, k, k_sq, k_sq)
        )
        vdc_pair_s = (
            'Diện tích $\\triangle A\'B\'C\'$ gấp $%s$ lần diện tích $\\triangle ABC$' % k,
            '''Sai. Vì $\\triangle A'B'C' \\backsim \\triangle ABC$ theo tỉ số đồng dạng $k = %s$ nên tỉ số diện tích bằng $k^2 = %s^2 = %s$. \\\\ Vậy diện tích $\\triangle A'B'C'$ gấp $%s$ lần diện tích $\\triangle ABC$.'''
            % (k, k, k_sq, k_sq)
        )

        while True:
            c_nb = random.choice([nb_pair_d, nb_pair_s])
            c_th = random.choice([th_pair_d, th_pair_s])
            c_vd = random.choice([vd_pair_d, vd_pair_s])
            c_vdc = random.choice([vdc_pair_d, vdc_pair_s])
            chosen = [c_nb, c_th, c_vd, c_vdc]
            true_count = sum('\\True' in item[0] for item in chosen)
            if 1 <= true_count <= 3:
                break

        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn\n'
            '{' + chosen[0][0] + '}\n'
            '{' + chosen[1][0] + '}\n'
            '{' + chosen[2][0] + '}\n'
            '{' + chosen[3][0] + '}\n'
            '\\loigiai{\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item ' + chosen[0][1] + '\n'
            '\\item ' + chosen[1][1] + '\n'
            '\\item ' + chosen[2][1] + '\n'
            '\\item ' + chosen[3][1] + '\n'
            '\\end{enumEX}}\n'
            '\\end{ex}\n'
            '\\end{minipage}\n\n'
        )
        return content
