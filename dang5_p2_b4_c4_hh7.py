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

def bt_dang5_p2_b4_c4_hh7(self):
    # Dạng 5: Tam giác ABC vuông tại A, lấy D trên BC sao cho BD = BA, kẻ DE vuông góc BC
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ab = random.choice([3, 5, 6, 7, 8, 9])
        goc_b = random.choice([30, 40, 50, 60])
        goc_abe = goc_b // 2

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (0,2.8);\n'
            '\\coordinate (C) at (4.8,0);\n'
            '\\coordinate (D) at (2.42,1.39);\n'
            '\\coordinate (E) at (1.62,0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (D)--(E) (B)--(E) (A)--(D);\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above right] {$D$};\n'
            '\\fill (E) circle (1pt) node[below] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho $\\triangle ABC$ vuông tại $A$ ($AB < AC$) có $AB = %s\\text{ cm}$, $\\widehat{ABC} = %s^\\circ$. Trên cạnh $BC$ lấy điểm $D$ sao cho $BD = BA$. Đường thẳng vuông góc với $BC$ tại $D$ cắt $AC$ tại $E$. %s Xét tính đúng sai của các khẳng định sau:'
            % (ab, goc_b, hinh_ve)
        )

        nb_da_1_d = '\\True $\\triangle ABE = \\triangle DBE$ theo trường hợp cạnh huyền – cạnh góc vuông'
        nb_da_1_s = '$\\triangle ABE = \\triangle DBE$ theo trường hợp cạnh huyền – góc nhọn'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Xét $\\triangle ABE$ vuông tại $A$ và $\\triangle DBE$ vuông tại $D$ có cạnh huyền $BE$ chung và $BA = BD = %s\\text{ cm}$ (giả thiết). Vậy $\\triangle ABE = \\triangle DBE$ (cạnh huyền – cạnh góc vuông).' % ab

        th_da_1_d = '\\True Tia $BE$ là tia phân giác của góc $ABC$ và $\\widehat{ABE} = %s^\\circ$' % goc_abe
        th_da_1_s = 'Tia $BE$ không phải là tia phân giác của góc $ABC$'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Vì $\\triangle ABE = \\triangle DBE$ nên $\\widehat{ABE} = \\widehat{DBE} = \\dfrac{\\widehat{ABC}}{2} = \\dfrac{%s^\\circ}{2} = %s^\\circ$. Do đó tia $BE$ là tia phân giác của góc $ABC$.' % (goc_b, goc_abe)

        vd_da_1_d = '\\True $EA = ED$'
        vd_da_1_s = '$EA > ED$'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Vì $\\triangle ABE = \\triangle DBE$ nên hai cạnh tương ứng bằng nhau, suy ra $EA = ED$.'

        vdc_da_1_d = '\\True Đường thẳng $BE$ vuông góc với đoạn thẳng $AD$'
        vdc_da_1_s = 'Đường thẳng $BE$ song song với đoạn thẳng $AD$'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Gọi $H$ là giao điểm của $BE$ và $AD$. Xét $\\triangle ABH$ và $\\triangle DBH$ có $BA = BD$, $\\widehat{ABH} = \\widehat{DBH}$ và $BH$ chung, suy ra $\\triangle ABH = \\triangle DBH$ (c.g.c). Do đó $\\widehat{BHA} = \\widehat{BHD} = \\dfrac{180^\\circ}{2} = 90^\\circ$, hay $BE \\perp AD$.'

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
