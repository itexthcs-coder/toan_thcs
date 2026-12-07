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

def bt_dang13_p2_b4_c4_hh7(self):
    # Dạng 13: Ba đường cao của tam giác đều ABC cắt nhau tại H
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        canh = random.choice([6, 8, 10, 12, 14])
        nua_canh = canh // 2

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (4.0,0);\n'
            '\\coordinate (A) at (2.0,3.46);\n'
            '\\coordinate (D) at (2.0,0);\n'
            '\\coordinate (E) at (3.0,1.73);\n'
            '\\coordinate (F) at (1.0,1.73);\n'
            '\\coordinate (H) at (2.0,1.15);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D) (B)--(E) (C)--(F);\n'
            '\\draw[line width=1pt] (2.0,0.25)--(2.25,0.25)--(2.25,0);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\fill (E) circle (1pt) node[right] {$E$};\n'
            '\\fill (F) circle (1pt) node[left] {$F$};\n'
            '\\fill (H) circle (1pt) node[above left] {$H$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho $\\triangle ABC$ đều có cạnh bằng $%s\\text{ cm}$ (ba cạnh bằng nhau, ba góc bằng nhau và mỗi góc bằng $60^\\circ$). Kẻ ba đường cao $AD, BE, CF$ cắt nhau tại $H$. %s Xét tính đúng sai của các khẳng định sau:'
            % (canh, hinh_ve)
        )

        nb_da_1_d = '\\True $\\triangle ABD = \\triangle ACD$ theo trường hợp cạnh huyền – góc nhọn'
        nb_da_1_s = '$\\triangle ABD = \\triangle ACD$ theo trường hợp cạnh góc vuông – góc nhọn kề'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Xét $\\triangle ABD$ vuông tại $D$ và $\\triangle ACD$ vuông tại $D$ có cạnh huyền $AB = AC = %s\\text{ cm}$ và $\\widehat{ABD} = \\widehat{ACD} = 60^\\circ$. Vậy $\\triangle ABD = \\triangle ACD$ (cạnh huyền – góc nhọn).' % canh

        th_da_1_d = '\\True $D$ là trung điểm của cạnh $BC$ và $BD = %s\\text{ cm}$' % nua_canh
        th_da_1_s = '$BD = %s\\text{ cm}$ và $CD = %s\\text{ cm}$' % (nua_canh + 1, nua_canh - 1)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Vì $\\triangle ABD = \\triangle ACD$ nên $BD = CD = \\dfrac{BC}{2} = \\dfrac{%s}{2} = %s\\text{ cm}$, hay $D$ là trung điểm của cạnh $BC$.' % (canh, nua_canh)

        vd_da_1_d = '\\True $\\triangle BFC = \\triangle CEB$ theo trường hợp cạnh huyền – góc nhọn'
        vd_da_1_s = '$\\triangle BFC = \\triangle CBE$ theo trường hợp cạnh huyền – góc nhọn'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Xét $\\triangle BFC$ vuông tại $F$ và $\\triangle CEB$ vuông tại $E$ có cạnh huyền $BC$ chung và $\\widehat{FBC} = \\widehat{ECB} = 60^\\circ$. Vậy $\\triangle BFC = \\triangle CEB$ (cạnh huyền – góc nhọn).'

        vdc_da_1_d = '\\True $HA = HB = HC$'
        vdc_da_1_s = '$HA > HB > HC$'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Từ $\\triangle BFC = \\triangle CEB$ suy ra $\\widehat{FCB} = \\widehat{EBC}$. Xét $\\triangle HDB$ vuông tại $D$ và $\\triangle HDC$ vuông tại $D$ có $HD$ chung và $DB = DC$ nên $\\triangle HDB = \\triangle HDC$ (hai cạnh góc vuông), suy ra $HB = HC$. Tương tự $HA = HB$, vậy $HA = HB = HC$.'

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
