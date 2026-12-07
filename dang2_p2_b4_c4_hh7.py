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

from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import time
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
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def bt_dang2_p2_b4_c4_hh7(self):
    # Dạng 2: Hai đường cao hạ từ hai điểm cách đều đỉnh của góc nhọn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        oa = random.choice([5, 6, 7, 8, 9, 10, 12])
        goc_xoy = random.choice([40, 50, 60, 70])
        goc_phan_giac = goc_xoy // 2

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (X) at (5.2,0);\n'
            '\\coordinate (Y) at (50:5.2);\n'
            '\\coordinate (A) at (4.0,0);\n'
            '\\coordinate (B) at (50:4.0);\n'
            '\\coordinate (H) at (50:2.57);\n'
            '\\coordinate (K) at (2.57,0);\n'
            '\\coordinate (I) at (25:2.84);\n'
            '\\draw[line width=1pt] (O)--(X) (O)--(Y) (A)--(H) (B)--(K) (O)--(I);\n'
            '\\draw[line width=1pt] (2.57,0.25)--(2.82,0.25)--(2.82,0);\n'
            '\\fill (O) circle (1pt) node[below left] {$O$};\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (H) circle (1pt) node[above left] {$H$};\n'
            '\\fill (K) circle (1pt) node[below] {$K$};\n'
            '\\fill (I) circle (1pt) node[right] {$I$};\n'
            '\\node[below] at (X) {$x$};\n'
            '\\node[above left] at (Y) {$y$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho góc nhọn $\\widehat{xOy} = %s^\\circ$, trên tia $Ox$ lấy điểm $A$, trên tia $Oy$ lấy điểm $B$ sao cho $OA = OB = %s\\text{ cm}$. Kẻ $AH \\perp Oy$ ($H \\in Oy$) và $BK \\perp Ox$ ($K \\in Ox$). Gọi $I$ là giao điểm của $AH$ và $BK$. %s Xét tính đúng sai của các khẳng định sau:'
            % (goc_xoy, oa, hinh_ve)
        )

        nb_da_1_d = '\\True $\\triangle OAH = \\triangle OBK$ theo trường hợp cạnh huyền – góc nhọn'
        nb_da_1_s = '$\\triangle OAH = \\triangle OBK$ theo trường hợp hai cạnh góc vuông'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Xét $\\triangle OAH$ vuông tại $H$ và $\\triangle OBK$ vuông tại $K$ có $OA = OB = %s\\text{ cm}$ và $\\widehat{O}$ là góc nhọn chung. Vậy $\\triangle OAH = \\triangle OBK$ (cạnh huyền – góc nhọn).' % oa

        th_da_1_d = '\\True $OH = OK$ và $AH = BK$'
        th_da_1_s = '$OH = BK$ và $AH = OK$'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Vì $\\triangle OAH = \\triangle OBK$ nên các cặp cạnh tương ứng bằng nhau, suy ra $OH = OK$ và $AH = BK$.'

        vd_da_1_d = '\\True $\\triangle IAK = \\triangle IBH$ theo trường hợp cạnh góc vuông – góc nhọn kề'
        vd_da_1_s = '$\\triangle IAK = \\triangle IBH$ theo trường hợp cạnh huyền – cạnh góc vuông'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Ta có $AK = OA - OK$, $BH = OB - OH$. Vì $OA = OB$ và $OK = OH$ nên $AK = BH$. Hai tam giác vuông $\\triangle IAK$ (vuông tại $K$) và $\\triangle IBH$ (vuông tại $H$) có $AK = BH$ và $\\widehat{AIK} = \\widehat{BIH}$ (đối đỉnh), nên $\\widehat{IAK} = \\widehat{IBH}$. Do đó $\\triangle IAK = \\triangle IBH$ (cạnh góc vuông – góc nhọn kề).'

        vdc_da_1_d = '\\True Tia $OI$ là tia phân giác của góc $xOy$ và $\\widehat{xOI} = %s^\\circ$' % goc_phan_giac
        vdc_da_1_s = 'Tia $OI$ không phải là tia phân giác của góc $xOy$'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Từ $\\triangle IAK = \\triangle IBH$ suy ra $IK = IH$. Xét $\\triangle OKI$ vuông tại $K$ và $\\triangle OHI$ vuông tại $H$ có $OI$ chung và $IK = IH$, nên $\\triangle OKI = \\triangle OHI$ (cạnh huyền – cạnh góc vuông). Suy ra $\\widehat{KOI} = \\widehat{HOI} = \\dfrac{%s^\\circ}{2} = %s^\\circ$, hay tia $OI$ là tia phân giác của góc $xOy$.' % (goc_xoy, goc_phan_giac)

        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
            if 1 <= sum('\\True' in ans for ans in answers) <= 3:
                break

        combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
        combined_th = list(zip([th_da_1], [loigiai_th_1]))
        combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
        combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))
        shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
        shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
        shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
        shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
