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

def bt_dang10_p2_b4_c4_hh7(self):
    # Dạng 10: Điểm M nằm trong góc vuông xOy và cách đều hai cạnh Ox, Oy
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        kc = random.choice([3, 4, 5, 6, 7, 8, 9])

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (X) at (4.0,0);\n'
            '\\coordinate (Y) at (0,3.6);\n'
            '\\coordinate (A) at (2.4,0);\n'
            '\\coordinate (B) at (0,2.4);\n'
            '\\coordinate (M) at (2.4,2.4);\n'
            '\\draw[line width=1pt] (O)--(X) (O)--(Y) (M)--(A) (M)--(B) (O)--(M);\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0) (2.4,0.25)--(2.15,0.25)--(2.15,0) (0,2.4)--(0.25,2.4)--(0.25,2.15);\n'
            '\\fill (O) circle (1pt) node[below left] {$O$};\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (M) circle (1pt) node[above right] {$M$};\n'
            '\\node[below] at (X) {$x$};\n'
            '\\node[left] at (Y) {$y$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho điểm $M$ nằm bên trong góc vuông $xOy$. Kẻ $MA \\perp Ox$ ($A \\in Ox$) và $MB \\perp Oy$ ($B \\in Oy$). Biết $MA = MB = %s\\text{ cm}$. %s Xét tính đúng sai của các khẳng định sau:'
            % (kc, hinh_ve)
        )

        nb_da_1_d = '\\True $\\triangle OAM = \\triangle OBM$ theo trường hợp cạnh huyền – cạnh góc vuông'
        nb_da_1_s = '$\\triangle OAM = \\triangle OBM$ theo trường hợp cạnh huyền – góc nhọn'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Xét $\\triangle OAM$ vuông tại $A$ và $\\triangle OBM$ vuông tại $B$ có cạnh huyền $OM$ chung và $MA = MB = %s\\text{ cm}$. Vậy $\\triangle OAM = \\triangle OBM$ (cạnh huyền – cạnh góc vuông).' % kc

        th_da_1_d = '\\True $\\widehat{AOM} = \\widehat{BOM} = 45^\\circ$'
        th_da_1_s = '$\\widehat{AOM} = 30^\\circ$ và $\\widehat{BOM} = 60^\\circ$'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Vì $\\triangle OAM = \\triangle OBM$ nên $\\widehat{AOM} = \\widehat{BOM} = \\dfrac{\\widehat{xOy}}{2} = \\dfrac{90^\\circ}{2} = 45^\\circ$.'

        vd_da_1_d = '\\True Độ dài đoạn thẳng $OA$ bằng $%s\\text{ cm}$' % kc
        vd_da_1_s = 'Độ dài đoạn thẳng $OA$ bằng $%s\\text{ cm}$' % (kc + 2)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Trong $\\triangle OAM$ vuông tại $A$ có $\\widehat{AOM} = 45^\\circ$ nên $\\widehat{AMO} = 90^\\circ - 45^\\circ = 45^\\circ$, suy ra $\\triangle OAM$ vuông cân tại $A$. Do đó $OA = MA = %s\\text{ cm}$.' % kc

        vdc_da_1_d = '\\True Tia $OM$ là tia phân giác của góc $xOy$'
        vdc_da_1_s = 'Tia $OM$ không phải là tia phân giác của góc $xOy$'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Vì tia $OM$ nằm giữa hai tia $Ox, Oy$ và $\\widehat{AOM} = \\widehat{BOM} = 45^\\circ$ nên $OM$ là tia phân giác của góc $xOy$.'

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
